# Milestone prompts

Paste one fenced block at a time. Replace [evidence] or [issue] only when present. Each block ends with a testable outcome. M1 can finish as a documented failed or partial experiment. Local feature development can continue with fixtures; the release gates in M6 still apply.

## M0 · Local app and a visible frame

```text
Read AGENTS.md and the PRD. Inspect the repository, choose supported Next.js App Router, React, TypeScript and pnpm versions, and record them. Scaffold alongside the kit without overwriting it. Implement /lab in the actual app, register a local-only fixture adapter and load the two MP4s. Render a native inline player with time in milliseconds and a resettable target marker. Use the asset identities in fixtures/media.json. Offer a visible unavailable state on media error. Add unit checks for contain geometry plus a browser check for seek-to-12 and switching cuts. Run typecheck, lint, tests and a production build. Production mode must not expose fixture playback. Record actual commands, URL and evidence in STATUS.md. Stop after M0.
```

**Look for** the landscape clip at about frame 360 at 12 s and a differently positioned target when switching to portrait.

## M1 · Prove or reject the Drive adapter

```text
Read qa/MEDIA.md and the source-identity rules in docs/PRD.md. Implement a small authenticated or local development-only inspection screen. Parse supported links without fetching arbitrary URLs. Exercise the documented direct candidate first, then a permitted authorized relay candidate if needed. Keep the adapter modular. Run the invalid, restricted, resource-key, clean guest, range, overwrite and retained-revision cases available to you. Record device, identity, exact mode, ranges, seek error and byte cost. Ask for an actual Drive test file or phone result only if it is necessary for a missing case. Mark missing evidence untested. Produce a decision for playback and a separate decision for approval. Keep the fixture flow usable if Drive is blocked. Update STATUS.md and stop.
```

**Look for** an incognito guest seeking the same file that the owner previewed. A Drive login prompt or HTML preview page is a failed guest playback result.

## M2 · Sign in and publish a review

```text
Read the engineering schema and E routes. Implement verified email sign-up, login, logout, reset, owner dashboard and create-review workflow in an isolated Supabase project. Add migrations, RLS/grants and seed two synthetic editors. Add plan quota locking, validation tickets and atomic review-plus-V1 insertion. Permit fixture tickets in local/test only. Add title search, status filter and empty/error states. Run actual database integration tests for anonymous and cross-owner denial, concurrent quota consumption, expired ticket, duplicate create and rollback. Use the normal /dashboard and /dashboard/reviews/new routes in a browser smoke test. Record the CI/local commands and demo login setup without secrets. Update STATUS.md and stop.
```

**Look for** one owner seeing only their review after a refresh, with no orphan review when version creation fails.

## M3 · Share a link and admit a guest

```text
Implement guest invitation and join, share options, owner Copy/Rotate/Revoke and a guest workspace using the PRD access matrix and G routes. Use a public share ID plus secret fragment, encrypted owner copy, scoped opaque guest cookie and fresh live share checks. Build neutral expired/revoked and missing-invitation states. Keep two review tabs independent. Test owner/guest role separation, two guests with the same name, disabled history, tampered scope, expired session, logo/link previews and revoke during an open session. Ensure secret-bearing content is redacted and no review data is public-cached. Run A03–A05 and the relevant integration tests. Update STATUS.md and stop.
```

**Look for** a guest joining on a phone without creating an account. Revoking the link blocks future data requests from that open tab.

## M4 · Save a drawing and replay the note

```text
Implement the player, drawing tools, marker timeline, note list and draft composer in the shared editor/guest workspace. Use the canonical feedback JSON Schema and fixtures. Implement pen, line, arrow, rectangle and ellipse, undo/redo, responsive contain geometry, stable seek selection and text-only or general notes. Add own-note edit/delete, owner resolve/reopen, list filtering and pagination. Persist grouped shapes and the note atomically. Supply a scoped retry key, preserve failed drafts, and show a saved state only after commit. Run the fixture contract, geometry, device-size, lost-response, seek-race and two-browser reload tests. Include the 12.000 s check from A06–A10. Update STATUS.md and stop.
```

**Look for** a real persisted arrow on the same target after the editor opens a different browser size.

## M5 · Version history and approval

```text
Implement version publishing, link-follow-current, optional read-only guest history, submit receipt, request changes, approve and owner reopen. Use PRD transitions, expected revisions and locked transactions. Implement immutable playback binding, guest viewing receipt and open-count confirmation. Use immutable fixtures only in local/test and enforce feedback-only mode for eligible mutable sources. Test approve and publish concurrently, double approval, conflicting decisions, a changed open count, approval after a source change, reopening and authorization after revocation. Exercise both valid serialization orders where applicable. Run A11–A14 and record the exact verifiable source identity displayed in the receipt. Update STATUS.md and stop.
```

**Look for** V1 keeping its approval and feedback after V2 is published; V2 opens In review.

## M6 · Stage and release the beta

```text
Prepare a staging deployment with isolated services and release flags. Read qa/ACCEPTANCE.md, qa/MEDIA.md and docs/OPERATIONS.md. Run one complete two-browser journey, access tests, CI production build, media outage recovery, phone interaction and a staging restore drill. Add redacted monitoring, a clear compatibility message, privacy/terms/support pages, rate limits and review/account deletion. Record pending physical devices honestly. Use measured results to select full approval beta, explicitly feedback-only beta, or hold. Document why. Provide the exact staging smoke steps and rollback procedure. Leave live production deployment as a separately authorized action. Update STATUS.md and stop.
```

**Look for** a release decision tied to a named adapter, device evidence, measured cost and tested capabilities.

## M7 · Paid plans

```text
Use Razorpay sandbox, the commercial PRD and the operations runbook. Implement subscription checkout, webhook signature verification/deduplication, reconciliation, entitlement enforcement, cancellation and downgrade. Implement owner CSV export, grouped notifications with an outbox, replies and password-protected shares as separate passing slices. Respect the PRD role and version rules in every added route. Test duplicate and out-of-order webhooks, rejected signatures, over-limit restore, retryable email and safe CSV output. Keep unavailable plan benefits hidden. Run A17–A18, document a heavy-usage margin calculation using measured relay transfer, and keep live charging disabled pending release approval. Update STATUS.md and stop.
```

**Look for** paid limits changing after verified server events, and old reviews remaining readable after a downgrade.

## Repair a failed check

```text
Read the current STATUS.md. The failure is [issue]. Reproduce it with synthetic data and the smallest relevant existing check. Explain the observed failure, fix the responsible code path, add a focused regression case and rerun related checks. Retain all affected auth, version and retry guarantees. Report evidence and update STATUS.md before starting any unrelated feature.
```

## Resume in a fresh chat

```text
Read AGENTS.md, STATUS.md, the current milestone and its referenced contracts. Inspect the actual working tree. State the last demonstrated customer action, what remains unverified and the next acceptance ID. Resume only the earliest unfinished work that can run locally. If a provider-only test needs my input, record what it needs and continue independent fixture-backed work. Update STATUS.md with actual results.
```
