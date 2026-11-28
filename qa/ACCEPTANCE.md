# Acceptance tests

Use synthetic editors Ada and Ben in separate browser contexts and guests Kim and Kim in separate guest contexts. A repeated name must never confer access. Seed the 16-second landscape as V1 and portrait as V2. Keep each test independently repeatable and store outcomes in STATUS.md. These are acceptance scenarios for the product being built.

| ID | Action | Required observation | Level |
| --- | --- | --- | --- |
| A01 | Build with the lockfile, typecheck, lint and load the local fixture | Normal entry points work, blocked media has a readable error, production cannot register fixture mode. | CI / browser |
| A02 | Ada publishes, retries after lost response, and Ben queries the review | One review and V1; quota consumed once. Ben receives no record or owner-only fields. Direct database grants enforce the boundary. | DB / integration |
| A03 | Open an invitation as a link preview, then as a real guest | Preview GET exposes no review content or session. Named join issues scoped cookie. Secret is absent from logs and subsequent guest URL. | Browser / logs |
| A04 | Join two shares in the same browser, expire or revoke one | Other share still works. Revoked/expired share rejects subsequent reads, writes and relay ranges from its existing tab. | Browser / API |
| A05 | Disable approval, drawing and history individually. Try same guest name in another session | Disabled actions fail on the server. Drawing requires both flags. Only the original guest session can edit its note. | API / DB |
| A06 | On V1 at 12.000 s submit “Move the badge left” plus an arrow to (0.60,0.40) | Editor refreshes in another browser, selects note and sees target within 2 CSS px on known fixture; observed time within 100 ms. | E2E |
| A07 | Portrait video in a landscape box, landscape in a phone box, reverse drag and resize | No mark starting in the bar. Normalized rectangle stays on target before/after rotation. Touch input leaves the page usable. | Unit / real device |
| A08 | Save all five shapes, general note, blank body, invalid coordinates and a wrong schema version | Canonical fixtures agree with the actual API. Invalid submissions persist zero rows. General note has no marker. | Schema / API |
| A09 | Lose the reply after commit, retry identical input, then reuse key with different input | Same note and receipt on permitted retry. Changed payload gets conflict. Original draft clears only on acknowledgement. | Integration |
| A10 | Select A then B while A seeks, select an already-current timestamp and play | Only B’s drawing is visible. Same-time selection completes. Resuming hides overlay. Resolve/reopen changes only the note. | Browser |
| A11 | Different guests submit review, request changes, then approve an eligible cut | Submit records a receipt. Request changes records a reason/open note. Confirmed approval locks content. Owner can reopen with audited reason. | DB / E2E |
| A12 | Race approve against publish V2 and race two publishes from the same base | V1 approval may commit first and remain on V1, or stale approval is rejected. V2 always starts In review. Two simultaneous publishes from same base produce one next version. | Concurrent DB |
| A13 | Create note between approval confirmation and commit or replay decision | Changed open count triggers confirmation. Identical authorized retry returns original receipt. Competing stale decision gets conflict. | Concurrent DB |
| A14 | Modify source bytes, grant only mutable-source feedback, later remove source | Preserve prior notes, block mismatched timed writes. Approval requires the same guest’s unexpired immutable viewing receipt. Read historical decisions even if video disappears. | Integration + D06/D08 |
| A15 | On phone complete full journey including rotate, offline retry, keyboard/text alternative on desktop | Guest enters, draws, sees saved state, editor resolves, V2 is separate, approved V2 receipt names version and guest. No horizontal overflow at 360 CSS px. | Physical / E2E |
| A16 | Archive, restore at quota, delete synthetic review, restore staging backup | Active quota correct under concurrency; revoked shares stay revoked. DB records follow retention policy, Drive source still exists, backup can be restored. | Ops / DB |
| A17 | Sandbox checkout, invalid signature, duplicate, out-of-order events, cancel then downgrade | Entitlement changes from verified reconciled state. Old work readable, over-limit new activation blocked. Audit one logical effect per event. | Billing |
| A18 | Export CSV and retry two grouped notifications, reply on locked cut or protected link | Escaped text, correct version rows, one logical digest, no sensitive preview text, proper role checks and password verification. | Integration |

## Release evidence

Free beta requires A01–A16 as applicable to enabled features plus actual D-series provider results. In feedback-only beta, A11–A15 must still prove that ineligible approval is refused, and local immutable fixtures can exercise positive approval behavior. Clearly mark full provider approval as pending. Paid release also requires A17–A18, measured transfer economics and enabled benefits. Record every skipped or failed case with its effect on release scope.

**Manual five-minute demo.** Ada publishes the landscape review. Kim follows the shared link on a second device and draws an arrow to the target at 12 seconds. Ada selects the note, checks the alignment, resolves it and publishes portrait V2. Kim opens the original link and sees V2 with an empty checklist. On an approval-eligible source she explicitly approves V2, then Ada opens the history and sees the approval only on V2. Repeat revocation with Kim’s tab still open.
