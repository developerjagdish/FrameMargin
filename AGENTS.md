# FrameMargin repository instructions

Read STATUS.md, docs/PRD.md and the current milestone in prompts/BUILD.md when starting a new task. Use docs/ENGINEERING.md for persistence and auth, contracts/HTTP.md for routes and contracts/feedback.schema.json for feedback syntax. If contracts disagree, record the exact mismatch and reconcile the affected files in the same change. Keep the Markdown PRD authoritative during development; regenerate its reading copy when publishing an edition.

Implement the current milestone in small changes. Keep the project runnable at the normal entry point. Reuse the chosen Next.js App Router, Supabase and native-video design. Commit a lockfile. Keep real keys in local environment variables. A fixture is explicitly labeled, available only in local/test, and cannot count as provider evidence. A browser limitation is a recorded result.

## Rules that protect the product

- Validate guest/owner authorization server-side for each object and operation. Revocation and history flags apply to reads, mutations and new relay requests. Privileged DB access lives behind narrowly scoped services.
- Treat each published version as independent. Store normalized shape coordinates and integer milliseconds. Always lock and check the expected version before writing. Persist notes and their shapes together.
- Use distinct identities for app sign-in, Drive authorization and guest sessions. Guest-entered names are display labels. A guest cannot edit another session’s notes.
- Approve only a currently writable version playing immutable, identifiable bytes. Preserve decision receipts. Display a clear feedback-only state for otherwise eligible mutable sources.
- Import the current feedback schema or verify a Zod implementation against all fixtures. Add a test for any newly fixed contract defect.
- Reuse the same idempotency key on uncertain retries. Never count a resolved note or a successful checkout redirect as a version approval or paid entitlement.
- Preserve unrelated files. Local/staging development is the default. The milestone prompts do not authorize production deployment, live billing, deletion of actual data or changing a customer’s Drive permissions.

## Definition of done for one agent session

Run the relevant commands and state exactly which ran, their outcome, and any missing external evidence. Update STATUS.md with milestone, user-visible demonstration, changed files, decisions, remaining blockers and next task. Keep screenshots and observations free of tokens, names, private videos and customer content. Leave failing checks visible and fix failures in scope before declaring completion.
