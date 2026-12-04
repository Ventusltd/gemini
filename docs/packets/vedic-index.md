# VEDIC seven SatNav source contracts

Seven source-admitted commands, not executable Vedic bindings or field certification. Existing commands 62–65 remain separate. Exact source spans and input/output contracts below. Function signatures shown only where inspected; otherwise symbol and pinned source span.

## Ventusltd/vedic- | main | 1a2433bd5605e0beb36bc88eb0738d73ee0b2c5c
https://github.com/Ventusltd/vedic-/tree/1a2433bd5605e0beb36bc88eb0738d73ee0b2c5c

- data/satnav-source-contracts.json | https://github.com/Ventusltd/vedic-/blob/1a2433bd5605e0beb36bc88eb0738d73ee0b2c5c/data/satnav-source-contracts.json

- docs/SATNAV-SEVEN-COMMANDS-20261129.md | https://github.com/Ventusltd/vedic-/blob/1a2433bd5605e0beb36bc88eb0738d73ee0b2c5c/docs/SATNAV-SEVEN-COMMANDS-20261129.md

RECORD GPS TRACK

createTrackRecorder({fixQuality,maxGapMs=10000,maxPoints=20000}={})

Inputs: Fix-quality classifier, timestamped WGS84 fixes with accuracy in metres, optional gap and point limits

Output: Session recorder with lifecycle controls, accepted or rejected fixes and segmented snapshots.

Limits: Session-only; no GPS watch, persistent storage or access inference. Rejected fixes, pauses and gaps split tracks.

Evidence: https://github.com/Ventusltd/gridatlas/blob/2cc9238caaeeac87de71187e9eae3c7823277d38/tools/satnav/track/recorder.mjs#L4-L26

Source SHA-256: 1cd03f6710e3da36e7acad809ea5fb4ceb7ef92642d356577961f02b61e8d678

FOLLOW WAYPOINTS

createWaypointGuidance

Inputs: Geographical maths and compass modules, uniquely identified WGS84 pins, timestamped GPS fixes

Output: Guidance state with next target, distance, bearing, remaining distance and bounded deviation information.

Limits: Direct guidance, not a safe route. Fresh usable fixes advance one pin; deviation is bounded to supported legs no longer than 1 km.

Evidence: https://github.com/Ventusltd/gridatlas/blob/2cc9238caaeeac87de71187e9eae3c7823277d38/tools/satnav/guidance/ordered.mjs#L22-L116

Source SHA-256: 6bb5ed6df1ace1d1e3c1093fd480f2edb71470649c699d5d76781df5b1bb8547

DETECT GATE CROSSING

createGateHandoff(plan, maths, compass)

Inputs: Agreed gate plan with geometry and width, saved road route, maths and compass modules, timestamped GPS fixes

Output: Road or field leg, crossing or manual entry state, quality and available guidance metrics.

Limits: Requires an agreed unlocked gate and validated road geometry for automatic crossing. Uncertainty, gaps and ambiguous positions can prevent transition. Does not grant access; physical acceptance unverified.

Evidence: https://github.com/Ventusltd/gridatlas/blob/2cc9238caaeeac87de71187e9eae3c7823277d38/tools/satnav/walk/gate/handoff.mjs#L10-L122

Source SHA-256: 5a69f0e9ff833a3a8f7a05245d491aff9d05f0fc51bd13d2023291758ba058bc

CONDUCT FIELD SURVEY

createFieldSurvey

Inputs: Fix-quality classifier, distance function, timestamped GPS fixes and planned WGS84 pins

Output: Survey session with recorded distance, track features, perimeter and role-labelled GeoJSON export.

Limits: Maximum 20,000 measured points; gaps and pauses break distance accumulation. Planned and measured geometry remain separate. Not survey-grade positioning.

Evidence: https://github.com/Ventusltd/gridatlas/blob/2cc9238caaeeac87de71187e9eae3c7823277d38/tools/satnav/survey/model.mjs#L27-L131

Source SHA-256: 1b4524430c654913678f71988c7e70647e5eb34f48367d38f74efca513de0f5c

SAVE OFFLINE PLAN

mountOfflinePlan

Inputs: DOM container, selected pins callback, distance and bearing functions, secure browser with service worker and Cache Storage

Output: Offline plan controls and a locally cached standalone HTML plan after the user presses Save.

Limits: Saves 2–20,000 planned pins, not offline satellite maps or live GPS navigation. Browser support, permissions and cache availability apply.

Evidence: https://github.com/Ventusltd/gridatlas/blob/2cc9238caaeeac87de71187e9eae3c7823277d38/tools/satnav/field-reliability/offline-plan.mjs#L137-L179

Source SHA-256: c375317ac14298b33159eba2f82c6e1186755651fc0ca139299c53284c715fac

IMPORT ENGINEERING LAYOUT

readLayout

Inputs: GeoJSON object or JSON text, supported layout schema and WGS84 coordinates

Output: Validated survey layout features with geometry and role metadata.

Limits: Rejects unsupported CRS, empty layouts and more than 64,000 coordinates. Import is not route approval; selecting a walking route is a separate operation.

Evidence: https://github.com/Ventusltd/gridatlas/blob/2cc9238caaeeac87de71187e9eae3c7823277d38/tools/satnav/interchange/layout-import.mjs#L70-L85

Source SHA-256: e54651bd77b4e9d02cdf4f9e6eafad63a97e69bcb8530649d1eb2627796c5495

DETECT DESTINATION ARRIVAL

createDirectWalk

Inputs: Maths and compass modules, ordered targets and timestamped GPS fixes with accuracy

Output: Direct guidance session reporting choose, waiting, guiding or complete, with distance and bearing where available.

Limits: For a single target, distance plus reported accuracy must be at most 15 m on a fresh fix. Multiple targets delegate to ordered guidance; no access or survey certification.

Evidence: https://github.com/Ventusltd/gridatlas/blob/2cc9238caaeeac87de71187e9eae3c7823277d38/tools/satnav/walk/direct.mjs#L13-L43

Source SHA-256: 0d980972ff3c4883e9898c41deced7741aa34d6a4520b329e8d703cd9c9ad042
