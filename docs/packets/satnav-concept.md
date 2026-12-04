# SatNav GPS continuity and field navigation

Repository satnav-concept returned 404; canonical Ventusltd/satnav is used. The packet filename is a compatibility alias. Complete 16-file inventory of SatNav main; GridAtlas files are selected.

Standalone SatNav has a scope page and frozen preview navigation app, compass and place modules. GridAtlas owns larger field navigation implementation.

Existing createTrackRecorder({fixQuality,maxGapMs=10000,maxPoints=20000}={}) checks quality, monotonic timestamps and gaps. Existing createGateHandoff(plan, maths, compass) requires agreed unlocked gate, validated road geometry, 35 m proximity and accuracy-aware crossing sequence. Do not add a second GPS watch or replace gate authorisation with radial proximity.

Next task: investigate stationary drift and teleport rejection before distance accumulation. Supply minimal regression and patch; Gemini's report supplied neither code nor tests.

## Ventusltd/satnav | main | ea69138ca5d5a9632233220e5cbe1cd3f1c83432
https://github.com/Ventusltd/satnav/tree/ea69138ca5d5a9632233220e5cbe1cd3f1c83432

- .github/workflows/public-scope-served.yml | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/.github/workflows/public-scope-served.yml

- .github/workflows/public-scope.yml | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/.github/workflows/public-scope.yml

- LICENSE | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/LICENSE

- README.md | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/README.md

- diary/20261129-satnav-gridatlas-full-teleprint-review.md | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/diary/20261129-satnav-gridatlas-full-teleprint-review.md

- docs/diary/2026-11-29-code-census-and-reflection.md | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/docs/diary/2026-11-29-code-census-and-reflection.md

- docs/diary/2026-11-29-first-live-field-test.md | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/docs/diary/2026-11-29-first-live-field-test.md

- preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/manifest.json | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/manifest.json

- preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/nav/app.mjs | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/nav/app.mjs

- preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/nav/compass.mjs | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/nav/compass.mjs

- preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/nav/index.html | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/nav/index.html

- preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/nav/place.mjs | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/nav/place.mjs

- preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/vendor/grid-distance-maths/LICENSE | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/vendor/grid-distance-maths/LICENSE

- preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/vendor/grid-distance-maths/NOTICE | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/vendor/grid-distance-maths/NOTICE

- preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/vendor/grid-distance-maths/src/geodesy.mjs | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/preview/9698781539e549deaa6ecaa4a2b34610c1f9fd29/vendor/grid-distance-maths/src/geodesy.mjs

- scope/index.html | https://github.com/Ventusltd/satnav/blob/ea69138ca5d5a9632233220e5cbe1cd3f1c83432/scope/index.html

## Ventusltd/gridatlas | main | f944f8dcbc09cd09c0895f0126682ec241cd576f
https://github.com/Ventusltd/gridatlas/tree/f944f8dcbc09cd09c0895f0126682ec241cd576f

- tools/satnav/track/recorder.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/tools/satnav/track/recorder.mjs

- tools/satnav/track/recorder.test.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/tools/satnav/track/recorder.test.mjs

- tools/satnav/walk/gate/handoff.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/tools/satnav/walk/gate/handoff.mjs

- tools/satnav/walk/gate/handoff.test.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/tools/satnav/walk/gate/handoff.test.mjs

- tools/satnav/walk/direct.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/tools/satnav/walk/direct.mjs

- tools/satnav/guidance/ordered.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/tools/satnav/guidance/ordered.mjs

- tools/satnav/orientation/heading.test.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/tools/satnav/orientation/heading.test.mjs

- tools/satnav/survey/model.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/tools/satnav/survey/model.mjs

- tools/satnav/survey/model.test.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/tools/satnav/survey/model.test.mjs

- tools/satnav/interchange/layout-import.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/tools/satnav/interchange/layout-import.mjs

- tools/satnav/regional/valhalla-provider.test.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/tools/satnav/regional/valhalla-provider.test.mjs

- atlas/modules/g204-gps-camera.js | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/atlas/modules/g204-gps-camera.js

- atlas/modules/unified-destination-contract.mjs | https://github.com/Ventusltd/gridatlas/blob/f944f8dcbc09cd09c0895f0126682ec241cd576f/atlas/modules/unified-destination-contract.mjs
