# Media feasibility worksheet

**Current evidence status:** Live Drive delivery, retained revision downloads, relay economics and physical phones have not been verified for this project. The two bundled clips are synthetic controls.

## Run the experiment

1. Open preview/index.html and test both fixtures. At 12.000 s the burned-in frame is approximately 360. V1’s target center is (0.60, 0.40) and V2’s is (0.30, 0.62). Keep the original files so that source changes can be tested deliberately.
2. Upload copies of the fixtures to a Drive account you control. Create test cases with explicit sharing permissions. Never use client footage as a test fixture. Record access mode and a redacted case ID.
3. Inspect metadata using the documented API under the access context planned for delivery. For eligible public-link mode, verify the guest in a fresh browser with no Google session. Preserve required resource keys in permitted API calls. For editor-connected mode, test the selected-file permission grant; an app login alone does not grant Drive access.
4. Attempt a documented direct media source. Log response status, media type, actual usability, whether custom authorization is needed, whether URLs expire and whether bytes identify an immutable revision. Do not treat a download or an iframe screenshot as a playable native source.
5. If needed, test a bounded authorized streaming relay using stored file references and live revocation checks. Capture 200, 206, 416, Content-Range, truthful byte lengths, cancel and resumed seek. Use a host suited to streaming and measure actual transfer. Check current host-specific limits before committing to the architecture.
6. Try a version-bound path with a retained binary revision, authorized by the editor. Play ranges before and after replacing the current file. Every range must still address the selected revision. Verify the source ID in the viewing receipt. If permission or retention prevents this, record approval as unavailable.
7. Perform cold startup and seeks near start, middle and end, ten repetitions per claimed browser/profile. Measure requested time, observed mediaTime/currentTime fallback, burned-in frame or visible scene, absolute error, time to first frame, latency, failure and bytes. Repeat expired/revoked/source-changed cases. Use real iOS Safari and Android Chrome before claiming phone support.

| Case | Setup | Passing observation |
| --- | --- | --- |
| D01 | Local V1 and V2 controls | Native playback, steady seek, expected target and frame. No provider inference. |
| D02 | Eligible downloadable public binary | Clean guest plays and seeks without logging into Google. |
| D03 | Link that actually requires a resource key | Correct permitted API flow succeeds. Omission gives a readable access outcome. |
| D04 | Restricted download, private file without grant, folder, Google-native or unsupported codec | Correct actionable failure. No alternate branch weakens the restriction. |
| D05 | Editor authorizes a selected file | Only the chosen file is eligible. Revoke authorization and verify failure and reconnection UI. |
| D06 | Replace bytes while a guest is open, then reload | Recheck suspends mutable-source timed writes, exposes existing notes and invites editor to publish a new version. |
| D07 | Expire URL or interrupt network | Reauthorize, refresh permitted source, resume position only if identity matches. Preserve draft. |
| D08 | Retained revision, then replace current bytes | Old revision still delivers the same bytes through every range, or approval is disabled. |
| D09 | Disable link while relay is playing | Subsequent range fails. Already buffered content may play. Source authorization outside FrameMargin is independently explained. |
| D10 | 10 MB, 100 MB, 500 MB and 1 GB cohorts, 720p/1080p, portrait/landscape | Record time, errors and bytes per tested cohort. Publish only supported cohorts. Add 1:1, 4:5 and variable frame rate before claiming them. |
| D11 | Quota exceeded, deleted file or provider outage | Readable outcome; comments remain accessible. Retry transient faults with a bounded backoff. |

For a clean, mobile guest first try iOS Safari and Android Chrome. Desktop pilot runs use Chrome/Edge, Firefox and macOS Safari. Test iPad, WhatsApp and Instagram embedded browsers separately. An “Open in browser” handoff must preserve the invitation and be explained to the guest. Do not name an untested platform as supported.

## Evidence row to copy

| Case/run | Build and date | Adapter / access | Device/browser/network | Source profile | Requested / observed ms | First frame / seek latency | HTTP/range, transfer | Outcome / evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D__ / __ | | | | | | | | UNTESTED |

## Decision to record in STATUS.md

- Playback mode and exact eligible profiles:
- Approval binding, range/overwrite result and permission conditions:
- Eligible attempts, successes, median/p95 startup and seek, transfer per review:
- Exclusions and customer-facing message:
- If relay is used, measured GB × current effective unit rate, compute and budget cap:
- Gate outcome: approval-enabled / feedback-only / hold Drive release.
- Owner, build and date of next experiment:

Provider references: [Drive downloads](https://developers.google.com/workspace/drive/api/guides/manage-downloads), [resource keys](https://developers.google.com/workspace/drive/api/guides/resource-keys), [revisions](https://developers.google.com/workspace/drive/api/guides/manage-revisions), [file metadata](https://developers.google.com/workspace/drive/api/reference/rest/v3/files), [Vercel function limits](https://vercel.com/docs/functions/limitations).
