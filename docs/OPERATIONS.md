# Staging, release and operating notes

## Set up in milestone order

| Stage | Configure | Verify |
| --- | --- | --- |
| Local prototype | Supported Node.js, pnpm, lockfile; copy needed values from .env.example | Local lab runs from /lab and CI uses the same package versions. |
| Development database | Supabase CLI with Docker or a dedicated dev project. Configure auth redirect origins, email verification/recovery and migration role. | Fresh DB migrates from zero. Isolated seed users work. Public credentials alone cannot read guest data. |
| Staging | Isolated Supabase + app host, HTTPS, exact callback URLs, mail sandbox, preview policy, secret store and telemetry redaction. | Publish staging build and run two-browser E2E. Test log redaction, RLS and backup restore before inviting a customer. |
| Drive | Enable only the chosen provider mode. For OAuth use the smallest appropriate file-scoped flow, exact redirects, protected refresh tokens and revocation support. Restrict any API key to its intended API and environment. | Pass the relevant D cases, record costs and list unsupported cases. Disconnecting the integration fences off future access. |
| Relay if selected | Bounded streaming host, timeout and byte budget, origin allowlist, range/abort handling and live authorization. | Measured first frame, seeks and per-review bytes. Alert on provider quota/errors and budget utilization. |
| Paid | Razorpay test credentials and webhook secret, email sender, plan entitlements and support inbox | All paid acceptance cases pass before enabling paid routes with live credentials. |

## CI and rollback

Have M0 define and document package scripts dev, lint, typecheck, test, build and test:e2e. M2 adds test:db. Configure CI in order: locked install, type/lint, unit, fresh DB migrations and integration, production build, critical Playwright tests. Keep DB secrets out of fork builds. Use test fixture mode only in the test environment; a production config verification step rejects fixture adapters before actual release.

Use expand/contract migrations. Apply the additive change in staging, test the current and preceding application builds, then release and observe. If a release fails, disable the affected feature or revert to the last compatible application build. Record the migration revision. Restore destructive data changes from a verified backup to a separate environment, compare row counts, references and sample decisions, then plan recovery with the owner. Never restore a production snapshot into a live database as a routine rollback step.

## Operator playbook

| Signal | Immediate action | Evidence to retain |
| --- | --- | --- |
| First-frame failures spike | Break down by source mode, device and status. Keep notes readable. Show retry or reconnect only when applicable. Pause the affected mode if needed. | Error category, device, sanitized request ID and counts. |
| Identity mismatch | Mark source changed, block timed writes/approval and invite editor to publish a new version. Preserve the earlier decision history. | Old/new provider identity references in restricted audit data. |
| Transfer cap near limit | Inspect actual bytes per review, repeat seeks and concurrency. Apply published cap and communicate when playback can resume. | Metered GB and invoice rate by environment. |
| Leaked invitation | Owner revokes or rotates share. End sessions and deny subsequent relay ranges. Recommend changing independent source sharing if the owner needs that too. | Share ID and revocation time only. |
| Payment disagrees with app | Verify event records and current provider subscription, reconcile idempotently. Keep historical reads available. | Event ID, reconciliation result and effective entitlement date. |
| Backup drill | Restore to fresh staging DB and compare counts, sample references, version history, grant configuration and sealed secrets handling. | Restore duration, backup age, data loss window and a signed-off smoke result. |

Before launch, publish actual data retention, support contact, deletion and backup expiry. Candidate defaults for pilot evaluation are a 24-hour local draft TTL, 30-day operational logs and a 30-day backup window if supported by the selected host. Verify actual settings before making promises. Limit support content access to documented requests and record the operator and reason.

## Billing and commercial logic

Active means a published, unarchived review. Selected hypothesis: Free 3, Freelancer 30, Studio 100. Free beta has no paywall checkout. Count the quota atomically both on first publish and restore. After downgrade, preserve access/editing on existing active work, allow archiving and block new activations until usage is below the cap. End paid access at paid-through for normal cancellation. For a payment failure, proposed grace is three days, disclosed before sale; reconcile provider status before enforcement.

A browser checkout return shows “Confirming payment.” Verify the webhook signature over the exact raw body before parsing; use the provider event ID to deduplicate. Save the event and queue its business effect atomically. Jobs are retryable. Use provider subscription state/period to prevent delayed older events undoing a newer fact. Reconcile missed events periodically. Test renew, fail, recover, cancel and downgrade in the sandbox.

Group feedback emails by review + recipient + time bucket (pilot default ten minutes). Use a unique outbox key and stable provider idempotency where available. Retry transient failures with backoff; route sustained failures to the operator. Avoid promising exactly-once transport when the provider cannot guarantee it. Export only authorized version-scoped fields; neutralize spreadsheet formula prefixes and quote CSV correctly.

Commercial sign-off records actual monthly revenue per editor, payment fees, database/email/compute allocation and measured media transfer. Include an example heavy editor and margin under repeated views. Publish only benefits which have acceptance evidence.
