# Build FrameMargin with an AI coding agent

1. Extract the whole ZIP. Open the extracted folder in your coding tool, with START-HERE.md and AGENTS.md at the project root. You can use Codex, Cursor, Claude Code or another agent with file access.
2. Double-click preview/index.html in a desktop browser. Choose “Go to 12 s,” then click the mint target. Choose “Narrow view,” play briefly and use “Replay 12.000 s.” Switch cuts to see that each version has its own list. This local lab uses only the included clips and keeps marks in memory.
3. Paste the prompt below in the agent. Let it implement one milestone and run its checks. For an existing Next.js repository, copy the kit in on a separate branch and merge any pre-existing AGENTS.md manually.
4. After each milestone, open the resulting application and perform the short acceptance check yourself. Read the agent’s evidence in STATUS.md. Paste the next milestone block from prompts/BUILD.md.

## First prompt to paste

```text
Open AGENTS.md, STATUS.md, docs/PRD.md and the M0 section of prompts/BUILD.md. Build M0 in this folder. Inspect the existing files before scaffolding. Keep the design pack and the local player lab working. Implement the Next.js fixture screen, run M0’s automated checks and provide the exact command and URL I can use to see it. Update STATUS.md with evidence and the next unfinished milestone. Stop after M0.
```

An agent can start M0 with the two included MP4s. A local Node.js toolchain is needed to build the app. Hosted accounts and paid services are unnecessary for the first milestone. M1 needs controlled Drive test links and clean browser/device access to produce live results. M2 needs either the local Supabase stack (CLI and Docker) or an isolated development Supabase project. Enter credentials through the local environment; keep their values out of agent transcripts and Git.

## Check what came with the kit

- docs/PRD.md is the product specification. FrameMargin-PRD.docx is its reading copy.
- prompts/BUILD.md contains eight milestone prompts, a repair prompt and a new-chat handoff prompt.
- docs/ENGINEERING.md and contracts/HTTP.md define the database, permissions, transactions and API boundaries.
- contracts/feedback.schema.json and fixtures/feedback-cases.json contain the canonical payload and expected outcomes. fixtures/media.json gives the dimensions, target and SHA-256 for each original clip.
- qa/MEDIA.md is the Drive experiment worksheet. qa/ACCEPTANCE.md and docs/OPERATIONS.md cover the beta, paid release and rollback.
- .env.example separates local, provider and paid settings. STATUS.md records which claims are backed by evidence.

Optional fixture check from the extracted folder, with Python 3 and the jsonschema package installed:

```sh
python -m pip install "jsonschema>=4.18,<5"
python qa/check_kit.py
```

Expected output: 14 feedback cases and 2 video digests passed. This check validates the materials bundled here. Product tests come from the implementation milestones.

Optional real-browser lab smoke test, using a Playwright Chromium build with H.264 support:

```sh
python -m pip install playwright
python -m playwright install chromium
python qa/test_player_lab.py
```

This checks local playback, seek, responsive marker replay and version isolation. Real Drive and physical device tests are recorded separately in qa/MEDIA.md.
