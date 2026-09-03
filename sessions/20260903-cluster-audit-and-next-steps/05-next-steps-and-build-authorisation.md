# Next Steps & Build Authorisation Protocol

**Authorised by:** Vikram Kumar (Lead Architect)  
**Coordinated across:** Claude Opus 5, OpenAI Codex, Antigravity / Gemini  
**Target:** Safe, gated development avoiding cross-agent collisions

---

## 1. Non-Overlapping Lane Assignments

```
┌──────────────┬────────────────────────┬────────────────────────────────────────────────────────────────────────┐
│ Agent        │ Primary Repository     │ Authorised Responsibilities                                            │
├──────────────┼────────────────────────┼────────────────────────────────────────────────────────────────────────┤
│ Claude       │ gridatlas              │ UI composition, mobile bottom sheets, MapLibre shaders, browser testing│
│ Codex        │ data-grid-gb           │ Civil literature, SHA-256 manifests, data model verification           │
│ Gemini       │ gemini                 │ CI/CD consolidation, cluster audit, defect synthesis, build briefs     │
└──────────────┴────────────────────────┴────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Execution Phases & Gates

### Phase 0: Immediate Integrity Gating (P0 & P1 Defects)
1. **Fix Defect F3 (Transformer Double-Count)**:
   * Location: `gridatlas/atlas/parts/202609012350-substation-intelligence-body.js:134`.
   * Action: Deduplicate transformer units by unique ID at the site envelope level (`new Set(voltages.flatMap(b => b.transformers.map(t => t.id || t.name))).size`).
   * Verify: Cowley card displays **5 transformers** (down from 10); 484 sites corrected.
2. **Fix Reg1 (Mobile HIDE LAYERS App Blanking)**:
   * Location: `gridatlas` `#gridatlas-dash-toggle` handler.
   * Action: Retarget from `.dashboard` to `.scada-wrapper` (`index.html:111`).
   * Verify: Clicking HIDE LAYERS collapses the legend without unmounting `.map-container`.
3. **Fix Reg2 (Deep-Link Coordinate Fallback)**:
   * Location: `gridatlas/atlas/cartridges/202609011141-place-global-search-v9-5.js:497`.
   * Action: If `!repdRef` but `lat`/`lon` are present, call `map.flyTo([Number(lon), Number(lat)], zoom)`.
4. **Gate**: Re-run `node tools/proofs/run-current.mjs` $\rightarrow$ 629/629 checks must pass.

### Phase 1: Deploy Jam Resolution & Literature Sealing
1. **Fix Defect F1 (PipelineNews Deploy Jam)**:
   * Location: `pipelinenews/atman/202608262014-build-pages.py:904`.
   * Action: Allow `pointer_commit` to be an ancestor of `HEAD`, or restrict `pages.yml` trigger paths.
   * Verify: Release `202609030009-pipelinenews` deploys green to GitHub Pages.
2. **Commit Codex's Specs**:
   * Commit untracked files in `data-grid-gb`:
     - `docs/routing/LITERATURE_REVIEW.md`
     - `docs/routing/LEGACY_LAYER_AUDIT.md`
     - `docs/routing/METHOD_AND_LIMITATIONS.md`
     - `sources/routing-sources-manifest.json`
   * Update `README.md` in `data-grid-gb`.

### Phase 2: Calibrated Corridor Screening Metric
1. **Incorporate Calibrated Route Factor**:
   * Do **not** build a 275k-node graph router.
   * Use the calibrated empirical formula:
     $$\text{Corridor Length} \approx 1.245 \times \text{Great-Circle Distance}$$
   * Add text next to distance metric:
     `15.76 km straight · ~19.6 km corridor estimate (x1.245, 73% of GB cable circuits within 15%)`.
2. **Qualify "Nearest" Superlative (Defect F4)**:
   * Update cards to state: *"Nearest 400 kV substation: Cowley · 15.76 km (among 57% of substations with published coordinates)"*.

### Phase 3: Additive UI Delivery
1. **Implement 44px Touch Action**:
   * Add `Explore route corridors ▸` button on project cards.
   * Opens mobile bottom sheet (avoiding conflict with map panning).
   * Desktop: Use free `contextmenu` (right-click) slot.
2. **Neon Voltage Styling**:
   * Render straight/calibrated neon corridor lines coloured by target substation voltage (400 kV, 275 kV, 132 kV, 66 kV, 33 kV).
3. **Gate**: 5-minute Chrome idle test; zero WebGL LineAtlas texture buffer leaks.
