# Cluster Findings & Defect Register

**Status:** Authoritative across Claude, Codex, and Gemini  
**Audit Date:** 2026-09-03 01:35 BST

---

## The Master Defect Register

```
┌──────┬──────────────┬──────────────────────────────┬────────────────────────────────────────────────────────┐
│ ID   │ Repository   │ Defect Category              │ Exact File & Line Location                             │
├──────┼──────────────┼──────────────────────────────┼────────────────────────────────────────────────────────┤
│ F1   │ pipelinenews │ Deploy Jam (25 red runs)     │ atman/202608262014-build-pages.py:904                  │
│ F2   │ gridatlas    │ Substation Name Collision    │ atlas/parts/202609012350-substation-body.js:51         │
│ F3   │ gridatlas    │ Transformer Double-Count     │ sld-sandbox-v9-8.js:1016, substation-body.js:134      │
│ F4   │ gridatlas    │ 43% Unlocated Subs Superlative│ state.nearest across 384 blind connection points      │
│ F5   │ gridatlas    │ Unpinned Branch Fetch        │ connection-points.v3.json fetched from 'main'          │
│ F6   │ estate       │ Root Landing Page 404s       │ companies, data-gb-electricity, data-interconnectors   │
│ F7   │ estate       │ Standing Red CI (37 runs)    │ data-gridatlas watchdog, 241 globalgrid2050 workflows  │
│ Reg1 │ gridatlas    │ Mobile HIDE LAYERS Blanks App│ #gridatlas-dash-toggle targeting .dashboard (v9.74)    │
│ Reg2 │ gridatlas    │ Deep-Link Camera Starvation  │ 202609011141-place-global-search-v9-5.js:497           │
└──────┴──────────────┴──────────────────────────────┴────────────────────────────────────────────────────────┘
```

---

## Detailed Defect Telemetry

### F1 — PipelineNews Deploy Gate Contradiction
* **Severity**: Live site 5 days stale; 25 consecutive failed Pages deploys.
* **Code Location**: `pipelinenews/atman/202608262014-build-pages.py:904`
  ```python
  require(pointer_commit == git_text(root, "rev-parse", "HEAD"),
          "live pointer commit is not deployment HEAD")
  ```
* **Failure Mechanism**: `pages.yml` triggers on `releases/*-pipelinenews/**`. Normal feature work produces commits where `pointer_commit` is an ancestor of HEAD rather than HEAD itself. Every ordinary feature push triggers a deploy that the gate is mathematically guaranteed to refuse.
* **Action Required**: Either relax the gate to require `pointer_commit` be an ancestor of HEAD, or narrow `pages.yml` trigger paths strictly to pointer update commits.

### F2 — Substation Name Normaliser Stripping Distinctive Suffixes
* **Severity**: 60 to 69 sites (6.8% to 7.5% of network) bound to wrong assets.
* **Code Location**: `gridatlas/atlas/parts/202609012350-substation-intelligence-body.js:51`
  ```javascript
  const NOISE = /\b(SUBSTATION|SUB STATION|SUBSTN|GRID|SUPPLY|POINT|GSP|NATIONAL|POWER|
                   STATION|WIND|FARM|WINDFARM|OFFSHORE|ONSHORE|EXTENSION|
                   400KV|275KV|132KV|66KV|33KV|11KV|NGET|SSE|SP|SHE)\b/g;
  ```
* **Failure Mechanism**: The normaliser strips `ONSHORE`, `OFFSHORE`, and `EXTENSION`—the exact words that distinguish physically separate converter stations and substations. 30 to 34 keys collide (e.g. `MORAY EAST ONSHORE` vs `MORAY EAST OFFSHORE`), binding whichever record loaded first.
* **Corroborating Proof**: The cable dataset contains 15 geometrically impossible circuits where straight-line distance exceeds published cable length (e.g. straight 0.30 km vs published 0.18 km).

### F3 — Site-Wide Transformer Overstatement (1.91× across 93.98% of sites)
* **Severity**: Misleads users on site equipment capacity across 484 sites.
* **Code Location**: `gridatlas/atlas/cartridges/202609012211-sld-sandbox-v9-8.js:1016` & `atlas/parts/...-substation-intelligence-body.js:134`
  ```javascript
  band.transformers.push(published);
  // ...
  transformers: voltages.reduce((sum, band) => sum + band.transformers.length, 0)
  ```
* **Failure Mechanism**: 94.7% (1,394 of 1,472) of transmission transformers connect two voltage buses at the *same* physical site. The code pushes the transformer into each voltage band and then sums the bands, doubling the count ($5 + 5 = 10$ at Cowley).
* **Action Required**: Deduplicate transformer unit IDs at the site level, while preserving the per-voltage band winding counts.

### F4 — "Nearest" Superlative Asserted Over 56.66% Coverage
* **Severity**: Superlative claim is factually unsupportable.
* **Failure Mechanism**: 384 of 886 connection points (43.34%) carry no coordinates. For 400 kV substations, 141 of 355 sites (39.7%) are blind to distance queries. "Nearest 400 kV substation: Cowley" is nearest among known sites, not in the physical network.
* **Action Required**: State the coverage percentage on cards wherever "Nearest" appears, until upstream geocoding resolves the 384 sites.

### F5 — Shipped Cartridges Fetching from Unpinned Branch
* **Severity**: Supply chain integrity vulnerability.
* **Code Location**: Cartridges fetch `raw.githubusercontent.com/Ventusltd/data-grid-gb/main/derived/connection-points.v3.json`.
* **Failure Mechanism**: An immutable release can silently change its numbers when `main` updates without a new Atlas cut.
* **Action Required**: Pin fetch URLs to an immutable commit SHA.

### Reg1 — Mobile HIDE LAYERS App Blanking (v9.74 Regression)
* **Severity**: Complete black screen on mobile when pressing HIDE LAYERS.
* **Code Location**: `gridatlas/atlas/releases/.../index.html:22` vs `:111`
* **Failure Mechanism**: `#gridatlas-dash-toggle` collapses `.dashboard`. But `.dashboard` wraps the entire app including `.map-container` (line 36).
* **Action Required**: Retarget the toggle to collapse `.scada-wrapper` (line 111).

### Reg2 — Deep-Link Camera Starvation on Coordinate-Only Links
* **Severity**: Camera remains frozen at Lancaster (`[-3.5, 54.0]`) while lines draw in Essex.
* **Code Location**: `gridatlas/atlas/cartridges/202609011141-place-global-search-v9-5.js:497`
  ```javascript
  const repdRef = String(new URLSearchParams(window.location.search).get('repd_ref') || '').trim();
  if (!repdRef) {
    state.deep_link = { status: 'ABSENT', repd_ref: null, resolved: false, mapped: false };
    return; // <-- Exits before map.flyTo()
  }
  ```
* **Action Required**: If `!repdRef` but `latitude` and `longitude` are present, execute `map.flyTo([Number(lon), Number(lat)], zoom)`.
