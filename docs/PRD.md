# FrameMargin
Product requirements and build guide · Edition 2.0 · 27 November 2026

A freelance editor shares one review link. A client opens it on a phone, pauses on a frame, circles what needs changing and leaves a note. When the editor opens the note, FrameMargin returns to that moment and puts the circle back on the video. A second cut starts a fresh review on the same link.

## What to build first
Make one real exchange work across two separate browsers. Use the supplied 16-second landscape clip. At 12.000 s, the guest draws around the mint target and writes “Move the badge left.” Reload the editor view, open the note and check the mark against the visible target. Publish the portrait clip as V2. The V1 note must stay on V1.

| Release | Outcome a customer can observe |
| --- | --- |
| Local prototype | Play a fixture, seek to a visible frame number, place a mark, resize and replay. The included player lab demonstrates this interaction. |
| Private beta | A signed-in editor invites a guest, receives persisted feedback, resolves it and publishes a revision. Drive support names the exact access mode and devices that passed testing. |
| Approval-enabled release | A guest explicitly approves the bytes associated with a particular version. The editor can identify the approved cut after V2 is published. |
| Paid release | Verified payment events change server-side entitlements. Export, notifications and downgrade behavior have passed staging tests. |

## Using this guide with a coding agent
Extract the build kit into a project folder and paste the first prompt from START-HERE.md. Work through one milestone at a time. The agent records its tests, changed files and the next unfinished task in STATUS.md. A working fixture keeps development moving while Drive access is being tested.

The product keeps videos at their source. FrameMargin stores review records, shapes, access settings and decisions. Browser playback and a streaming relay, if selected, still transfer video bytes.

<!-- page -->
# Corrections to the original specification
These changes affect implementation or what an editor can promise a client. The original five drawing tools, guest access, version history, editor checklist and Next.js application remain central to the release.

| Original sections | Issue found | Decision for the build |
| --- | --- | --- |
| 10–11, 35 | “Ready” can be inferred from metadata or an editor preview. A client may have different access. | Require clean guest playback and seek evidence. Treat the direct path and authorized relay as separate experiments. |
| 16, 18, 22 | A file ID and a version number can still point to replaced bytes. A warning cannot establish which cut was approved. | Record a source identity per version. Gate approval on playback bound to immutable bytes. Preserve the decision if the source later disappears. |
| 4, 13–14 | Text shapes, replies and extra tools appear in specifications beside the five core drawing tools. | Ship pen, line, arrow, rectangle and ellipse. Text goes in the note. In-canvas text, replies and export have separate later tickets. |
| 5, 17, 24 | A display name is reusable and the editor and guest cookie models are conflated. | Attribute guest writes to a scoped session. Use an opaque HttpOnly guest cookie. Use the selected Supabase SSR integration for editor sessions. |
| 9, 14, 18 | Submitting notes, requesting changes, resolving notes and approving could set contradictory statuses. | Use the transition table. Submission is a receipt. Resolution is per note. Only a confirmed guest decision can approve a version. |
| 17, 22 | A hash supports link verification but cannot reconstruct a link for the dashboard’s Copy action. | Store a lookup hash and an authenticated-encrypted copy of the secret. Decrypt only in the owner’s Copy handler. |
| 22–23 | Two payload examples disagree on shape IDs, style defaults and wrapper fields. Concurrent changes lack a stale-write contract. | Use one feedback schema, one version in the route, scoped idempotency keys and explicit revision checks. |
| 28, 33–35 | Proposed prices, dates and a “production-ready” label can be read as commitments. | Use evidence gates. Instrument transfer cost, mobile playback and a complete review cycle before public claims or paid checkout. |

<!-- page -->
# The editor and guest experience
## Editor journey
Sign up with email and password, verify, then sign in. Include password recovery, logout and session expiry. Add Google sign-in as an optional editor convenience after email works. Drive access consent is a separate user action when the selected provider mode requires it.

The dashboard starts with “Create review.” Cards show title, current version, state, open note count, last activity and a copy-link action. Support title search, state filters and recent activity sorting first. An empty dashboard offers a sample review. Use a local placeholder if a source thumbnail is unavailable.

The creation flow asks for a title and Drive link. Client name and instructions are optional. Explain the required source access for the chosen mode. Validate, preview, seek, then publish V1. On failure, preserve the form and display the next action. The share dialog previews guest capabilities, expiration and history access before the editor copies a link.

## Guest journey
The invitation opens a minimal page. The client enters a display name, joins and lands on the current version. Put the title, version badge and playback above the fold. Show one primary action, “Add feedback.” It pauses the video and opens drawing and text controls. A client can also leave an untimed general note.

Show “Saving…” until commit, then “Saved at 00:12.000.” A failed save retains the draft and offers Retry. The client can finish with “Submit review,” request changes, or confirm “Approve V2” when available. The confirmation names the version and states how many notes remain unresolved.

## Layout and accessibility
| Surface | Required behavior |
| --- | --- |
| Editor desktop | Player and marker timeline on the left, revision checklist on the right. Selecting a note highlights its marker and restores its shapes. |
| Guest phone | Inline video, thumb-friendly controls and a feedback sheet. Preserve draft when rotating. Use expanded inline playback when native fullscreen hides overlays. |
| Keyboard and assistive tech | Named controls, visible focus, keyboard-seekable timeline, live save announcements and a text list alternative to every marker. Offer text-only feedback for clients who cannot draw. |
| Marketing | Show a playable fixture demo, supported formats, pricing only for available plans, plus privacy, terms and support. Explain when a source can still be opened outside FrameMargin. |

<!-- page -->
# Google Drive and media delivery
Start with one downloadable MP4 containing H.264 video and AAC audio. Accept HTTPS Drive file-view and open-by-ID links. Extract the file ID and resource key, reject folders and Google-native document types, then use a provider adapter with fixed API origins. Check permissions under the identity actually used to retrieve bytes. [1–3]

| Experiment | What must be demonstrated | Decision |
| --- | --- | --- |
| Direct browser source | A documented provider URL plays in a clean guest browser, including iPhone Safari. Test repeated seeks, expiry and resource-key links. | Offer only the combinations that pass. A preview iframe or a successful download alone cannot pass this gate. |
| Authorized relay | An editor explicitly connects an eligible file if required. A relay checks the guest or owner for every range, streams permitted bytes and stops on disconnect. | Select only after verifying permission, range behavior, hosting limits and cost. The API host handles small JSON requests. |
| Neither path passes | Show a clear unsupported-source state and keep the fixture integration available locally. | Hold the Drive release. A public alternate provider requires a recorded product decision. |

Drive documents current blob downloads and partial reads. Some link-shared files need a resource-key request header. A native video element cannot attach arbitrary Drive authorization headers through its src attribute. A signed-in editor’s browser is insufficient evidence for the guest path. [1–3]

## Protecting the identity of a cut
For feedback on a mutable source, store the best observable identity, revalidate on open, resume and timed writes, and suspend playback and new timed notes on a mismatch. If the adapter cannot compare a meaningful identity, keep the source in the lab. A checksum captured once cannot bind all future range responses. A marked change never silently reassigns existing notes.

Approval requires an immutable playback reference for the exact version, a fresh server check and a session-bound viewing receipt. A candidate Drive approach uses a retained binary revision and authorized revision-specific reads for every byte range. Google documents a Keep Forever requirement for downloading historical blob revisions. Test permission and retention explicitly. Any change to Drive retention needs the editor’s informed action. [1, 4]

If reliable playback works but immutable playback does not, invite users to a clearly labeled feedback-only beta. Disable approval with a visible reason. The full approval-enabled release requires passing both gates.

<!-- page -->
# Player, drawing and feedback
Use a native video element with inline playback. Playback, seeking, volume, speed, buffer state and drawing live in the browser. Keep the video and transparent Konva overlay inside one wrapper. On Play, hide selected drawings. When a note is selected, pause, seek and display only its saved shapes. Selecting an untimed note leaves the playhead in place.

## Space and time
For centered object-fit contain, compute scale as min(boxWidth/videoWidth, boxHeight/videoHeight). The visible rectangle is the scaled video, centered inside the wrapper. Subtract its offset, then divide pointer coordinates by its width and height. Keep values between 0 and 1. Reject new strokes starting in a black bar and clamp drags ending outside the picture. Scale line width against the shorter visible dimension.

Store time once per note as an integer number of milliseconds. Pause and settle the latest seek before saving. Use the presented frame’s mediaTime when available and fall back to currentTime. Ignore stale callbacks after another selection, source swap or seek. A seek to the current time must also finish without waiting for an event that may never fire. [5]

| User action | Contract |
| --- | --- |
| Draw and undo | Pen, line, arrow, rectangle and ellipse support touch and mouse. Group several shapes into one note. Undo/redo and clear apply to the current draft. |
| Save | Accept trimmed text alone, timed shapes alone or both. General notes have null time and zero shapes. Keep shape order. Validate on the server. |
| Switch or reload | Warn before discarding a dirty draft. If stored locally, key it to actor, review and version. On reconnect, revalidate before restoration and clear on successful save, logout or revoke. |
| Find a note | Timeline position is time/duration. Hide general notes from the timeline. Cluster dense markers and expose every item in the list. Include unresolved filter and timestamp sort. |
| Edit feedback | Guest can change or delete their own open-version feedback. Owner can edit their own notes and resolve/reopen any note on a writable current version. Mark edits and soft deletes. |

For the supplied constant-frame-rate clips, aim for a selected time within 100 ms and marker center within 2 CSS px of the expected position after resize. These are acceptance thresholds for the specified test setup. Variable-frame-rate material needs its own measured result. For keyboard use, Space toggles playback and arrows seek five seconds. Suppress shortcuts while typing.

<!-- page -->
# Versions, decisions and stale tabs
Store one current version pointer per review. A version has its own source identity, ordinal, state and monotonically increasing state revision. Archiving is a review-level action. Derive dashboard labels from the current version and archive flag. Keep validation drafts out of published review counts.

| Command | Who and when | Result |
| --- | --- | --- |
| Save note / resolve note | Allowed actor on a writable current version | Changes the feedback record only. Resolution leaves the version’s state intact. |
| Submit review | Guest with feedback permission, current writable version | Append a completion receipt for that guest and cut. Leave editing open for other reviewers. |
| Request changes | Guest with feedback permission, current writable version | Record a decision and set Changes requested. Include an existing open note or a short reason. |
| Approve version | Guest with approval permission, current writable version and eligible media | Confirm the named version and open-note count. Atomically append approval and set Approved. Lock content writes on this version. |
| Reopen version | Owner of an approved current version | Append an event with reason and set In review. Keep the earlier approval and reviewer snapshot in history. |
| Publish next version | Owner with a validated distinct source identity | Insert the next ordinal and update current pointer together. New version starts In review. All previous versions are read-only. |
| Archive / restore | Owner | Archive suspends guest access. Restore rechecks active-review entitlement and original link validity. Revoked links stay revoked. |

Approve and request-changes compete on the same expected state revision. The first valid transaction commits. A stale operation receives a conflict and prompts the guest to refresh. An already committed retry with the same key returns its original receipt after current authorization is checked. Duplicate submission after closing the browser must never silently approve a newer cut.

Existing share URLs follow the current version. On V2 publication, a V1 tab cannot write or approve V2. Show “A new version is available” and keep the draft associated with V1 for copying or discarding. History access is off for guests by default and read-only when enabled. The owner can always read prior notes and decisions unless the review has been deleted.

Display approval as “Approved by [guest-entered name] for V2” with time and source identity reference. This records the decision of someone using the invited link. Verified signatories and multi-person sign-off require a later identity workflow.

<!-- page -->
# Access and guest links
Use a 32-byte cryptographically random secret per share and a separate public share ID. The invitation format is /r/{shareId}#k={secret}. The landing GET shows a generic page. The browser sends the secret in the join POST, receives a scoped cookie and removes the fragment on successful exchange. Link unfurlers should see generic metadata. Disable third-party scripts and analytics on the invitation page.

Store the secret’s lookup hash and a separately encrypted copy for owner-only link copying. Keep the encryption key outside the database, version the key and use authenticated encryption with the share ID as associated data. Revocation is immediate for subsequent FrameMargin requests. Rotation creates a new invitation and revokes the previous one atomically.

| Permission | Owner | Guest with the active share |
| --- | --- | --- |
| Read current / history | Own review and all versions | Current version; historical reads only when enabled. |
| Add notes / draw | On current writable version | Feedback flag enables notes. Drawings additionally require the drawing flag. |
| Edit / delete a note | Own notes on writable version | Only the creating session on writable version. A reused name grants no access. |
| Decide / resolve | Resolve notes and reopen an approved version | Submit/request changes with feedback enabled. Approve only with separate approval permission and eligible media. |
| Share, publish, delete | Owner only | Guest actions never change review settings. |

Give guest cookies a share-specific name, Secure in production, HttpOnly, SameSite=Lax and bounded expiry. Bind the session to exactly one share and its review. Read current share flags, expiry, revocation, archive state and version scope on every guest operation, including playback resolution and relay ranges. Deleting a cookie ends the local session; also revoke its server record. Two review links in different tabs must work independently.

For editors use Supabase Auth with its supported Next.js SSR session refresh flow. Verify the user on the server, then check ownership near the data access. The browser-enabled editor integration has different cookie needs from the opaque guest cookie. Supabase secret/service-role credentials bypass normal RLS protections and stay in privileged server code. [6–8]

Apply same-origin checks to cookie-authenticated mutations, private no-store responses to protected routes, no-referrer and secret redaction to logs. A revoked session loses future access. Previously buffered video and independently public Drive files can remain available outside FrameMargin.

<!-- page -->
# Application and data architecture
Use Next.js App Router, strict TypeScript, Supabase Auth/PostgreSQL, Zod and React Konva. Start with server-rendered pages and client components for video, canvas and interactive controls. Use Tailwind and accessible primitives. Keep pointer samples and playhead updates local. Add a query cache for lists and mutations when it earns its place. Pin the chosen supported toolchain and commit the lockfile. [7–9]

| Area | Responsibility |
| --- | --- |
| src/app and components/review | Public landing, auth, private dashboard, editor workspace, invitation and guest workspace. Reuse the review UI with capabilities returned by the server. |
| src/server/auth and services | Resolve an editor or guest actor, authorize the resource and action, validate input and enforce transitions. Return restricted data-transfer objects. |
| src/server/media | Parse Drive links, inspect metadata, compare identities, resolve direct or relay transport and label approval eligibility. Register the fixture adapter only in local/test modes. |
| supabase/migrations and tests | SQL schema, constraints, grants and owner-read RLS. Privileged writes run through narrow transaction entry points. Store no video bytes. |
| tests plus CI | Vitest for geometry and policy, database integration for isolation and races, Playwright for two-browser review cycles, physical devices for release claims. |

## Persistent records
Reviews own versions and share links. Each session belongs to one share. Feedback belongs to one version and one author. Store grouped shapes in a schema-versioned JSONB field on the feedback row. Store decisions as append-only events, including actor, name snapshot, state revision and source identity at approval. Keep an idempotency ledger for retried commands.

Enforce composite references wherever a record carries both review and child IDs. Lock the review row when advancing the current version. Check the current pointer, state revision, note revision and share flags inside the write transaction as applicable. A failed save must leave neither a partial drawing nor a success receipt. Build the exact rules from docs/ENGINEERING.md.

## API boundary
Owner routes start at /api/editor. Guest routes start at /api/g/{shareId}. The same domain service evaluates both actors. The server derives identity from the session and version from the authorized route. The feedback body has one authoritative JSON Schema and valid/invalid fixtures. The full route inventory, inputs, errors and concurrency behavior are in contracts/HTTP.md.

<!-- page -->
# Quality, reliability and operations
A launch candidate must complete a two-browser review across two versions, plus device and access tests. A passing fixture certifies the application workflow only. Record live-provider measurements separately. Every result names build, environment, device, network, observation and evidence.

| Beta target | How to evaluate |
| --- | --- |
| Guest entry under 30 s median | Measure sample invite open to playable workspace across first-time beta guests. Report sample size and source/access mode. |
| Playback success at least 90% | Count eligible guest attempts reaching first frame divided by eligible attempts, broken down by browser and adapter. Show unsupported sources separately. |
| Feedback API under 500 ms p95 | Measure server processing on seeded reviews excluding external provider checks. Report dependency latency and user-perceived save duration separately. |
| Supported seek within 100 ms | Compare requested with presented time on the reference clips. Log failures, p95 latency and cold/warm seeks. |
| Recovery and isolation | Reload and retry during save, revoke an active guest, open another owner's ID, race V1 approve against V2 publish, restore a backup in staging. |

Record validation outcome, first frame, seek, saved note, resolved note, published version and approval receipt. Count distinct reviews that got a guest note followed by an owner action, or a guest approval. Exclude fixtures and internal demo data. Never log note bodies, shapes, secrets, raw source URLs or private titles.

Use separate development, staging and production databases, credentials and auth callbacks. CI installs from the lockfile, checks types and lint, runs unit/database/E2E tests and builds production. Apply versioned migrations once per environment. Prefer additive migrations so the preceding application build can run during rollback. The launch runbook covers provider outages, secret rotation, deletion, backups and restore evidence.

Initial limits are configurable hypotheses. Begin with 20 source checks/hour/editor, 30 feedback writes/minute/session and 20 guest joins/hour/IP with monitoring for shared networks. Limit feedback to 256 KiB and 50 shapes, 1,000 points per pen stroke, 2,000 characters of text and 60 for a guest name. Meter relay bytes and concurrency separately. Show retry timing on throttled requests.

<!-- page -->
# Commercial release and later work
Run an invite-only free beta first. Count an active review as published and unarchived, including an approved cut. The first plan gate is the number of active reviews, checked when publishing V1 or restoring an archived review. Create or restore concurrently under an owner-level lock so two tabs cannot exceed the entitlement.

| Plan hypothesis | Monthly price | Candidate entitlement |
| --- | --- | --- |
| Free | ₹0 | Three active reviews, core drawing, version history and share links. |
| Freelancer | ₹299 | Thirty active reviews, export and brand removal once those features ship. |
| Studio | ₹799 | One hundred active reviews, branding and additional settings once available. |

Before enabling checkout, measure relay transfer per active editor and model heavy usage. Example assumption only: 20 reviews × 3 viewers × 150 MB delivered per viewer = 9 GB of transfer per editor per month, before extra seeks or repeat viewing. Multiply measured GB by the hosting plan’s effective transfer rate and add compute, database, email and payment costs. Decide price and caps after a pilot.

## Paid and optional workflows
Use Razorpay test mode for the initial billing implementation. Verify raw-body signatures, deduplicate provider event IDs and reconcile delayed or out-of-order events against provider state. Grant entitlements after verified server confirmation. Store billing period and effective cancellation date. A downgrade preserves access to existing reviews and limits new activations. [10]

Group email notifications by review, link to a permitted page, and avoid sensitive content by default. Export an owner-only CSV of version, time, author label, note, drawing indicator and resolution state. Escape spreadsheet formulas in free text. Add replies under the parent note. Password-protected shares require a server-verified password in addition to the link secret.

Later tickets include verified approvals, agency accounts, custom domains, side-by-side comparison, additional providers, NLE exports and in-canvas text. Keep marketing gated by feature availability. A support dashboard, when needed, grants limited, audited access to customer records.

## Delivery order
M0 boot and fixture → M1 Drive experiment → M2 editor and reviews → M3 guest access → M4 notes and drawing → M5 revisions and decisions → M6 beta readiness → M7 paid release. M2–M5 can proceed using fixtures after an inconclusive M1. M6 public Drive claims and M7 checkout require their respective evidence. Each milestone has a copy-ready prompt and a handoff record in the build kit.

<!-- page -->
# Build kit and technical references
## Where the coding agent should look
| Question | File in the kit |
| --- | --- |
| How do I begin or resume? | START-HERE.md, AGENTS.md and STATUS.md |
| What should I ask the agent to build next? | prompts/BUILD.md |
| How should data, actors and transactions work? | docs/ENGINEERING.md and contracts/HTTP.md |
| Which feedback payloads must pass or fail? | contracts/feedback.schema.json and fixtures/feedback-cases.json |
| How do I demonstrate the player and test Drive? | preview/index.html, fixtures/*.mp4 and qa/MEDIA.md |
| How do I verify the release and operate it? | qa/ACCEPTANCE.md and docs/OPERATIONS.md |

## Primary references
These references describe the external systems. Runtime evidence for FrameMargin belongs in the milestone record.

[1] Google Drive · Download and export files. https://developers.google.com/workspace/drive/api/guides/manage-downloads

[2] Google Drive · Access link-shared files using resource keys. https://developers.google.com/workspace/drive/api/guides/resource-keys

[3] Google Drive · Choose API scopes. https://developers.google.com/workspace/drive/api/guides/api-specific-auth

[4] Google Drive · Manage file revisions. https://developers.google.com/workspace/drive/api/guides/manage-revisions

[5] MDN · requestVideoFrameCallback. https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/requestVideoFrameCallback

[6] Supabase · Server-side authentication advanced guide. https://supabase.com/docs/guides/auth/server-side/advanced-guide

[7] Next.js · Authentication and authorization. https://nextjs.org/docs/app/guides/authentication

[8] Supabase · Row Level Security. https://supabase.com/docs/guides/database/postgres/row-level-security

[9] Next.js · Route Handlers. https://nextjs.org/docs/app/getting-started/route-handlers

[10] Razorpay · Validate and test webhooks. https://razorpay.com/docs/webhooks/validate-test
