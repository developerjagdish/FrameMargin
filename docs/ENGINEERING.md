# Engineering contract

## Start with a walking skeleton

Use one Next.js App Router app with a pnpm lockfile, Supabase Auth, PostgreSQL and an isolated database per environment. Route handlers are the only browser-facing interface to review data. Server Components call the same authorized service functions directly. Only the player, canvas, timeline and interactive forms need client components. Make the fixture and Drive adapters return the same descriptor type. Gate the fixture registration on local/test configuration and fail startup on a production fixture configuration.

| Module | Input | Output or side effect |
| --- | --- | --- |
| media.parse | Supported Drive URL | Provider, validated file ID, resource key if present. Never fetch the pasted URL. |
| media.inspect | Parsed reference, permitted access context | Type, download capability, size, dimensions/duration if available, revision or content fingerprint, mutability, inspection time. |
| media.verify | Stored version, intended access mode | ready, changed, unavailable, restricted, unsupported or transient. Recheck permission on provider errors. |
| media.resolve | Authorized actor, published version | Short-lived playback descriptor with transport and expiry. Keep provider credentials server-side. |
| policy.can | Server actor, share, review, version, operation | Allow or stable error code. Run again under the same transaction as the write. |
| feedback.create | Actor, version route, validated body, request key | Persist one note and all shapes together, or roll back the whole command. |
| review.decide | Scoped guest, expected state revision, optional playback receipt | Append event, conditionally change state, return receipt and updated state revision. |

## Schema for the first migrations

Use UUID primary keys and timestamptz for server times. The table names below are the vocabulary for the API and UI. Choose text enums with CHECKs or PostgreSQL enums consistently. Hide private schema tables and token fields from Data API responses. Foreign keys should reject mismatched parentage even for privileged service calls.

| Relation | Required columns and constraints |
| --- | --- |
| reviews | id, owner_id → auth.users, title, instructions, optional client_name and description, current_version_id, archived_at, created_at, updated_at. Composite FK (id,current_version_id) → versions(review_id,id), deferrable for initial create. |
| versions | id, review_id → reviews, ordinal, state, state_rev ≥1, provider, provider_file_id, protected resource_key, source_identity, immutable_ref nullable, duration_ms >0, video_width/height >0, mime, size_bytes, source_status, created_at, updated_at. UNIQUE(review_id,id) and UNIQUE(review_id,ordinal). Keep source binding immutable from publication. |
| shares | public share ID as id, review_id, secret_hash UNIQUE, secret_ciphertext with key_id, expires_at, revoked_at, allow_feedback/drawing/approval/history, created_at, updated_at. UNIQUE(review_id,id). |
| guest_sessions | id, review_id, share_id, cookie_hash UNIQUE, display_name, expires_at, ended_at. Composite (review_id,share_id) → shares(review_id,id). UNIQUE(review_id,id). Preserve authorship after session expiry. |
| feedback | id, review_id, version_id, one of editor_user_id or guest_session_id (XOR), author_name_snapshot, timestamp_ms nullable, message, schema_version, shapes JSONB, status, note_rev, resolved_by, resolved_at, deleted_at, created_at, updated_at. Composite (review_id,version_id) and (review_id,guest_session_id) FKs. Duration bound checked in the transaction. |
| decisions | id, review_id, version_id, kind, guest_session_id or editor_user_id according to kind, display_name_snapshot, reason/message, open_count_snapshot, source_identity_snapshot, resulting_state_rev, created_at. Append only. Snapshot identity and viewing receipt reference required on approval. |
| viewing_receipts | Random opaque handle stored as digest, session_id, review_id, version_id, immutable_ref, state_rev, issued_at, expires_at. Used to bind the client preview to the decision. It cannot prove a human watched the whole video. |
| command_receipts | actor_kind + non-null actor_id, scope, command, idempotency_key, body_hash, resource_id, response_snapshot, created_at. Unique on actor + scope + command + key. No secrets in responses kept here. |
| P1 billing | customers linked to owner, subscriptions with provider IDs/status/paid-through, webhook_events unique by provider + event ID, entitlements derived from reconciled subscription, outbox with unique logical notification key. |

Indexes start at reviews(owner_id,updated_at DESC), versions(review_id,ordinal DESC), feedback(version_id,status,timestamp_ms,id), decisions(version_id,created_at), guest_sessions(share_id) and shares(secret_hash). Use a stable cursor on timestamp/id or creation/id. Page size 50, maximum 100. Fetch marker summaries independently of the first feedback page. Do not return ciphertext, editor emails, provider credentials or resource keys in public DTOs.

Store a versioned encryption key for owner Copy and use separate keys for OAuth tokens. Store only redacted settings in audit records. Create validation tickets with owner, binding, expiry and a consumed-by pointer; use an owner quota row initialized on account creation. Include updated_at on every record whose API compares expectedUpdatedAt. Treat a permission outage differently from a verified identity mismatch.

## Write transactions

1. **Create review.** Inspect the source server-side and create a validation ticket bound to owner, binding, access mode and expiry (default ten minutes). The browser must pass the preview and seek step. The publish command consumes the ticket, rechecks source and entitlement, locks the owner’s quota row, inserts review + V1 and sets the current pointer in one transaction. A failed first publish leaves the form reusable and the review invisible.
2. **Append a version.** Check owner and current pointer, lock the review, compare expectedCurrentVersionId, consume validation ticket, reject identical binding, allocate ordinal, insert and update pointer. Grant one winner for concurrent requests with the same base. Return conflict to the second request. Identical retries return the first version.
3. **Create or edit feedback.** Verify actor, share and writable current version. For timed notes check duration and current source identity. Enforce payload bytes, shape semantics and IDs. Save grouped shapes in the note row. Edits/deletes/resolution require expected note revision. Return the committed note and new revision. Keep authorship and created time immutable.
4. **Decide.** Obtain a short-lived fresh provider identity result first, then lock review, version and share in a consistent order. Recheck scope, state revision and current pointer. For approval, require an unexpired viewing receipt for the same guest, revision and immutable source. Create it after that guest reports successful playback of the authorized immutable descriptor. Under lock, recompute open count and compare with the confirmed number. If changed, ask for confirmation again. Append event and change version state together.
5. **Replay safely.** Check current access first. Under transaction lock/check the request ledger before freshness or expected-revision checks. For an identical completed request, return the original receipt while the actor still has access to its scope. Different normalized body with the same key returns IDEMPOTENCY_CONFLICT. Serialize simultaneous duplicates via a uniqueness constraint and transaction retry. Keep receipts for the lifetime of their resource in beta. Revocation always wins over later requests.
6. **Revoke or rotate.** In one transaction lock the share, revoke it and invalidate its sessions. Rotation additionally issues a new share and secret. A revoke and an in-flight write serialize against the same share row. Authorization at commit determines whether the write may complete.
7. **Delete.** Owner confirms by title, then queues/deletes the review and dependent content. Invalidate shares first. Purge decisions, receipts and other personal data alongside the review. Account deletion immediately blocks access and schedules dependent cleanup. Document backup expiry. Never call Drive delete.

Model review archive orthogonally to version state. Allowed version states are IN_REVIEW, CHANGES_REQUESTED and APPROVED. Submit appends a receipt and does not increment state_rev. Every accepted request-changes, approve or reopen increments state_rev. Approve and publish resolve against locked review/current/version rows. Handle a race where both operations can legitimately commit in order: a completed V1 approval remains attached to V1 when V2 is published.

## Access path

Use standard server-side Supabase Auth validation for editor identity, RLS on every exposed table and least-privilege grants. If exposing editor reads through the Data API, grant only necessary columns/views with ownership policies using auth.uid(). Keep joins scoped to the owner. Restrict application writes to server-only transaction functions with narrow DB grants. Guest cookies never become client-side database credentials. A server secret bypassing RLS needs the same per-object authorization in every service. Exercise database grants directly as anon and a second authenticated user.

For guest joining, use a random per-share secret and per-session cookie. Default session TTL is seven days capped at share expiry, with an immediate revocation check per operation. Use share-specific cookie names for concurrent invitations and prune expired sessions. The fragment stays in the browser until successful join. On refresh, prefer an existing active same-share session. Render a neutral re-open-invitation message if both secret and session are absent. Returning in a fresh browser creates a new actor. The same display name can belong to different people.

## Geometry and drafts

Subtract the wrapper's client-rect origin from pointer clientX/clientY before applying the visible-video offsets. Normalize both endpoints first; reverse drags still yield a positive rectangle. A canvas backing store may use devicePixelRatio, but use CSS pixels for bounds and pointer math exactly once. Save shape id/type/stroke/strokeWidth/opacity and normalized geometry. Distinct shape IDs per note. Reject zero-length lines/arrows, collapsed strokes and shapes extending beyond the picture. Allow 1e-9 for numerical extent comparisons. Color and opacity are required for every shape. See the JSON Schema and the semantic fixtures.

Use a monotonic selection generation to ignore a stale seek. Preserve the last presented media time for the current source and generation; fall back after a bounded wait if no frame callback arrives on a paused frame. Save only when paused on valid metadata. Local drafts include the idempotency key, version ID and schema version. Reuse the key for an identical uncertain save. If a user changes the draft, reconcile the old receipt before issuing a new key. Delete locally stored private drafts on logout, revoke or after a short expiry (24 hours proposed).

The public marketing demo may play a static, bundled sample clip independently. It has no connection to a customer workspace, validation ticket or fixture adapter. Exclude local fixture routes and adapters when deploying production.
