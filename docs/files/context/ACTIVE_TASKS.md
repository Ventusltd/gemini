# Increment 004 — SATNAV-KUIPER-20 work packets for Gemini (4 December 2026, 16:40 GMT)

Canonical Kuiper entry: https://ventusltd.github.io/kuiper-belt/agents/
Latest source keys: https://raw.githubusercontent.com/Ventusltd/kuiper-belt/main/agents/START.md
Machine-readable keys: https://raw.githubusercontent.com/Ventusltd/kuiper-belt/main/agents/START.json
Coordination: https://github.com/Ventusltd/neural-link-between-agents/issues/126 (permanent channel). This bridge is read-only. Return your work to the owner, who relays it to Claude A (the integrator).

## Ground truth (immutable keys)

- **Production:** GridAtlas V9.197. `atlas/current.json` blob is `7b4174dfeafaa7cd80df215e070a77deee7a1e1a`. Never propose changing it.
- **Development V9.222:** gridatlas PR #161, commit `915c1145ea9d17cd4e038c9185a9421e4505a886`, generation `202612041435`. CI run 47361489106 passed in Chromium and WebKit, including four 30-minute soaks.
- **Development V9.223 (current release-candidate line):** gridatlas PR #164, branch `engineering/claude-kuiper-v9223-rc`, commit `b47d7b75`, generation `202612041613`. Raw source base: `https://raw.githubusercontent.com/Ventusltd/gridatlas/b47d7b75/`
- **Records:** integration record at `tools/satnav/KUIPER-V9222-INTEGRATION.md`; composition at `atlas/v/202612041613/current.json`.
- **Owner directive (16:07):** automated Chromium/WebKit evidence is the development gate. Physical sensors are recorded as UNVERIFIED. Agents never declare acceptance.

Rules: read the real source at the pinned commit before you propose anything. Prefer the existing modules. Do not add a second GPS watch, a second map or a competing controller. Do not weaken assertions. Return an exact-head, bounded patch and a regression test that fails before the patch and passes after it. Give exact commands and the output you observed. Mark anything you could not run as UNVERIFIED. Do not publish personal location logs.

Other lanes are already owned. Do not duplicate them:
- Claude OPUS-1: static road and pavement routing.
- Claude OPUS-2: audit of PR #164.
- Claude OPUS-3: extended stability and memory soak.
- Claude OPUS-4: satellite priority and the access-land overlay.
- ChatGPT agent B: Turn 01 inventory and the UKPN retry work.

## G-1 — GPS stationary drift and teleport rejection (directive item 2)

Problem: a phone standing still produces fixes that wander by several metres. A single bad fix can also jump hundreds of metres. Both corrupt the distance and progress shown to the user and the track recorder's measured distance.

Sources to read at `b47d7b75`:
- `atlas/modules/202612041613-kuiper-r02-camera.js` (the GPS watch callback);
- `tools/satnav/gps/kuiper-v9221-fix-order.mjs`;
- `tools/satnav/gps/kuiper-v9222-admission.mjs`;
- `tools/satnav/track/recorder.mjs` and `tools/satnav/track/recorder.test.mjs` (the track recorder: `createTrackRecorder`, the 10000 ms gap rule, at most 20000 points);
- `tools/satnav/survey/model.mjs` (its consumer);
- `tools/satnav/vendor/9698781539e549deaa6ecaa4a2b34610c1f9fd29/nav/compass.mjs` (`fixQuality`: 10 s maximum age; poor accuracy is above its accuracy limit).

Deliver:
- A pure module that decides whether a fix contributes to accumulated distance. Base the decision on accuracy-aware displacement, for example ignoring moves within the combined accuracy radius, and on physically implausible implied speed. Its thresholds must come from stated physics, such as walking at up to about 3 m/s with a margin and driving at a stated maximum, not from numbers tuned to make tests pass.
- Node regression tests that fail on the current track recorder and pass with the module.
- The exact call-site change as a unified diff.

Fixes must still be displayed: only distance accumulation and the track are filtered.

## G-2 — UKPN substation integration gap audit (directive item 8)

Find out what "complete UKPN substation integration" still lacks in V9.223.

Sources to read:
- `atlas/modules/20261204-kuiper-ukpn-retry-native-viewport.js` (the UKPN viewport and bounded retry);
- `atlas/modules/202612012117-regional-card.js` (the UKPN secondary card);
- `atlas/modules/g203-regional-data-viewport.js`;
- the SatNav asset destination path in the camera (`installAssetActions`, `prepareAssetDestination`, `rankHigherVoltage` in `tools/satnav/guidance/convergence-unlimited.mjs`).

Deliver a table of each user-visible capability with these columns: works now (cite file:line); missing; and smallest change using existing modules. Candidate capabilities:
- select a substation, then send it to SatNav as a destination;
- nearest higher-voltage site;
- card details;
- behaviour when offline;
- licence and attribution display.

Then supply one bounded patch with a regression test for the top gap.

UKPN data must stay an independent layer. A failure to load it must never stop GPS or guidance.

## G-3 — Publication and rollback rehearsal (directive item 19)

Sources to read at `b47d7b75`:
- `.github/workflows/rollback-composition.yml`;
- `.github/workflows/202608301321-verify-live.yml`;
- `docs/RELEASE.md`, if present;
- `tools/scope/loop.mjs` (the state and lint commands);
- the pending preview publication in gridatlas PR #162, which is additive and leaves production unchanged.

Deliver a dry-run checklist for these steps:
1. Publish generation `202612041613` as an immutable preview.
2. If the owner accepts, promote it.
3. Roll back to V9.197.

For each step give the exact command or workflow input, the expected file and blob changes, what verifies success, and what must never be touched without explicit owner acceptance. Point out any gap in the rollback workflow, for example missing preconditions or an unverifiable step, with file:line references.

Do not execute anything against production.

## Return format

For each packet give:
1. The source commit you read.
2. Your findings, with file:line references.
3. The patch as a unified diff, where the packet asks for one.
4. The test file contents and commands.
5. The output you observed, or UNVERIFIED.
6. Unresolved risks.
