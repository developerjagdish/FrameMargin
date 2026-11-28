# Implementation handoff

The starting materials include the PRD, contracts, prompts, synthetic clips and a standalone browser lab. No milestone below is complete in the SaaS. Copy the evidence template after each working session.

| Milestone | Status | Evidence needed to close |
| --- | --- | --- |
| M0 · Next.js fixture screen | Ready to start | Local app URL, clean build, seek test. |
| M1 · Drive feasibility | Open | Mode-specific guest/device matrix, retained-revision result, cost decision. |
| M2 · Editor and records | Open | Auth and database isolation, atomic create and quota tests. |
| M3 · Guest invitations | Open | Two-session isolation, scoped cookies, revocation and history tests. |
| M4 · Annotations and checklist | Open | Persist/reload, mobile alignment, retry and filter tests. |
| M5 · Versions and decisions | Open | Approval races, exact binding, old-version evidence. |
| M6 · Free beta | Open | Two-browser E2E, physical device results, restore and release decision. |
| M7 · Commercial release | Open | Sandbox billing, downgrade, export, notifications and cost review. |

## Session entry

- Date, build/commit and environment:
- Milestone and exact acceptance IDs:
- Working user action and how to reproduce:
- Files changed:
- Commands run and actual output:
- Manual or provider checks, device and evidence:
- Decisions and reason:
- Blocked or untested, including who/what can unblock it:
- Next prompt or exact next task:

## Open product decisions

| Decision | Default while building | Evidence to change it |
| --- | --- | --- |
| Which Drive path can ship? | Fixture for local work. Direct and relay unverified. | M1 result and approved transfer budget. |
| Which versions can be approved? | Only immutable, verified playback bindings. | M1 demonstrates retained revision or equivalent immutable delivery. |
| Public support profile | Provisional MP4/H.264/AAC. | Actual tested sizes/devices and failure rates. |
| Public pricing, limits and retention | Proposed beta tiers, configurable limits. | M6 pilot evidence and M7 operational review. |

## Kit verification at handoff

The 14 supplied feedback examples passed the schema/semantic checker. Both video checksums matched, and both MP4 files decoded as 16-second H.264/AAC at 30 fps. The landscape reference displayed frame 360 at 12 seconds. The player’s JavaScript state handling was checked with simulated media events. The included Playwright smoke test still requires a Chromium build with functioning H.264 playback; a browser binary was unavailable during kit preparation. Live Drive and physical-device outcomes remain open.
