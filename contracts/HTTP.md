# HTTP contract

The table paths are relative to /api. E means /editor, G means /g/{shareId}. Where two namespaces appear, mount identical suffixes and call the same service. E always resolves a signed-in owner. G always resolves the share-specific cookie. IDs in paths are opaque UUIDs. The public invitation page is /r/{shareId}#k={secret}. The guest workspace is /g/{shareId}.

## Request and response conventions

Use HTTPS and JSON except media bytes. Reject unknown fields. Every mutation checks Origin for browser cookie auth. Auth-provider callbacks and signed billing webhooks use their own verification. Use the Idempotency-Key header (client-generated UUID) for review publish, version creation, feedback create, decisions, reopen, rotation and other commands that create durable records. Use expected revisions on edits, state transitions and stale version checks. An acknowledged retry returns the original resource ID and snapshot. The actor is always server-derived.

Success is {"data":...}. A list adds "page":{"nextCursor":null}. Errors are {"error":{"code":"STALE_VERSION","message":"V2 is now current.","requestId":"..."}}. On stale state, include the authorized current version ID and revision in error.details. Never include objects the caller cannot read. All guest/editor data and auth responses use Cache-Control: private, no-store. Return 201 on first creation, 200 for exact authorized replay, 204 on successful deletion where no body is needed.

| Method and path | Request essentials | Success |
| --- | --- | --- |
| POST E/media/validate | sourceUrl, optionally editor's file-grant reference | Validation ticket, expiry, source status, safe metadata and permitted preview descriptor. |
| POST E/reviews | title, optional instructions/clientName/description, validationTicket, previewPassed | Review + V1 IDs and state revision. Server independently verifies binding. |
| GET E/reviews | cursor, q, state, sort | Owner-only cards, counts, next cursor. |
| GET/PATCH/DELETE E/reviews/{r} | PATCH metadata, archive or restore with expectedUpdatedAt. DELETE exact confirmTitle. | Workspace summary, updated review or 204. |
| GET/POST E/reviews/{r}/versions | POST validationTicket, previewPassed, expectedCurrentVersionId | Version history or newly published version. |
| POST E/reviews/{r}/shares | expiresAt or null, four capability flags | Public share ID + invitation. Enforce allowDrawing implies allowFeedback. |
| GET/PATCH/DELETE E/shares/{s} | GET settings only. PATCH flags/expiry with expectedUpdatedAt. DELETE revokes. | Safe share settings or 204. Expiry/revocation apply to existing sessions. |
| POST E/shares/{s}/copy | Empty, owner session | Reconstructed invitation via no-store response. Rate limit and redact. |
| POST E/shares/{s}/rotate | expectedUpdatedAt | Replacement ID + invitation, previous share revoked atomically. |
| POST/DELETE G/session | Join sends secret + displayName. DELETE ends current server session. | Session-scoped cookie and safe workspace locator, or 204. |
| GET G/review | Active share cookie | Current version, role capabilities, safe review metadata and allowed history summaries. |
| GET E or G/versions/{v}/playback | Session plus version path | Transport, playable app/allowed URL, expiry, identity mode, binding ID and a short-lived guest playback challenge when approval is eligible. No raw provider credential. |
| POST G/versions/{v}/viewing-receipts | bindingId from immutable playback descriptor, expectedStateRev, playback challenge | After authorized playback acknowledgement, return opaque viewingReceipt with 10-minute TTL bound to session/version/identity/state. |
| GET E or G/versions/{v}/feedback | cursor, sort, filters | Paginated cards. General notes have null time. |
| GET E or G/versions/{v}/markers | Optional time window | Compact timed note IDs, times and resolution state. Avoid loading all drawings to paint a timeline. |
| POST E or G/versions/{v}/feedback | Body per feedback.schema.json | Created note with id, noteRev, author display and timestamp. |
| PATCH/DELETE E or G/feedback/{f} | PATCH create-body fields plus expectedNoteRev. DELETE expectedNoteRev + expectedStateRev. | Updated own note or soft deletion. Read and validate parent relationships from DB. |
| POST E/feedback/{f}/resolve or /reopen | expectedNoteRev, expectedStateRev | New note state/revision. |
| GET E or G/versions/{v}/decisions | Authorized version | Version-scoped event history with privacy-safe actor labels. |
| POST G/versions/{v}/decisions | kind submit/request_changes/approve, expectedStateRev. See decision specifics below. | Receipt, resulting version state and state revision. |
| POST E/versions/{v}/reopen | expectedStateRev, reason | Event and new state revision. |
| DELETE E/account | Recent reauthentication, exact confirmation | 202 deletion queued, sessions invalidated. |
| GET/HEAD authorized media path | Actor or bound relay credential plus current grant, optional single Range | Permitted byte response, 200/206/416 or safe failure. Only present in relay mode. |

The isolated relay must receive an audience-limited actor/version binding and verify live share/session status for every media request, including after its URL was issued. Resolve only stored provider IDs against fixed upstreams. Enforce timeouts, cancellation, bounded concurrency, backpressure and vetted redirects. Do not forward client credentials upstream. Keep Content-Type and applicable Content-Length, Content-Range and Accept-Ranges consistent with the actual body. Reject unsupported multiple ranges. The direct transport discloses that already-issued external URLs may remain usable for their provider-controlled lifetime.

## Canonical requests

POST /api/g/{shareId}/versions/{versionId}/feedback with Idempotency-Key set to a UUID. The name and version ID are absent from the body. Send the revision displayed by the workspace.

```json
{
  "expectedStateRev": 1,
  "timestampMs": 12000,
  "message": "Move the badge left.",
  "annotation": {
    "schemaVersion": 1,
    "shapes": [{
      "id": "00000000-0000-4000-8000-000000000003",
      "type": "ellipse",
      "centerX": 0.6, "centerY": 0.4, "radiusX": 0.06, "radiusY": 0.1,
      "stroke": "#20B293", "strokeWidth": 0.006, "opacity": 1
    }]
  }
}
```

For an approval-eligible response, bind the opaque playback challenge server-side to the session, version, immutable reference and expiry. On acknowledgement, validate and consume it before issuing the viewing receipt. A guest acknowledgement records a player event and does not certify viewing duration.

A general comment has timestampMs null, a nonblank message and an empty shapes array. Enforce 256 KiB on raw bytes before parsing, trim user text before storing, compare duration against the authorized version and apply the geometry rules in ENGINEERING.md. The schema file handles structural rules. The service enforces cross-field geometry, current source, authorship and authorization.

For submit, send kind and expectedStateRev. For request_changes, also send a nonblank reason or rely on a current open note verified by the server. For approve, send kind, expectedStateRev, viewingReceipt and confirmedOpenCount. Recompute that count under lock. If it changed, return 409 CONFIRMATION_CHANGED with the new count. A guest who can approve may approve with unresolved feedback only after confirming that count. Reject approval through every owner-only route.

| Status | Stable code examples | UI behavior |
| --- | --- | --- |
| 400 / 413 | INVALID_BODY / PAYLOAD_TOO_LARGE | Highlight inputs or offer to simplify the drawing. Preserve draft. |
| 401 / 403 / 404 | SESSION_EXPIRED / ACTION_DISABLED / RESOURCE_NOT_FOUND | Rejoin from original invitation or explain the permitted action. Conceal unrelated resource existence. |
| 409 | STALE_VERSION, STALE_STATE, STALE_NOTE, VERSION_LOCKED, SOURCE_CHANGED, IDEMPOTENCY_CONFLICT, CONFIRMATION_CHANGED, PLAN_LIMIT | Reload permitted data, keep draft on its original version or display quota. Never automatically rebind. |
| 410 / 422 | SHARE_UNAVAILABLE / SOURCE_UNSUPPORTED, SOURCE_RESTRICTED, APPROVAL_UNAVAILABLE | Show neutral link-unavailable screen or contextual source/approval guidance. |
| 429 / 503 | RATE_LIMITED / PROVIDER_TEMPORARY | Respect Retry-After and keep unsaved input. |

## Commercial endpoints (M7)

POST E/billing/checkout accepts a server-known plan code. GET E/billing returns reconciled entitlement, paid-through and cancellation state. POST E/billing/cancel schedules provider cancellation with idempotency. POST /webhooks/razorpay consumes verified raw bytes and provider event ID and queues reconciliation. GET E/versions/{v}/export.csv is gated by owner and export entitlement. POST E or G/feedback/{f}/replies authorizes the same version and writable state as feedback. A password-protected share adds password verification to G/session before issuance. Entitlements never rely on URL parameters from a checkout return page.
