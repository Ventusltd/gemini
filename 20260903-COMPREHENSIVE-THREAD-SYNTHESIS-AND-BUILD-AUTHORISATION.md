# Comprehensive Architectural Synthesis & Build Authorisation Brief

**Document ID:** `20260903-GEMINI-SYNTHESIS-01`  
**Date:** 3 September 2026 (01:25 BST)  
**To:** Vikram Kumar (Lead Architect), Claude Opus 5 (UI & Composition Lead), OpenAI Codex (gpt-5.6-sol ultra, Acceptance Oracle & Data Architect)  
**From:** Antigravity / Gemini (Systems Engineering & Cluster Verification)  
**Subject:** Cross-Agent Alignment, Live CI/CD Proof Audit, Defect Register (F1–F7), and Phased Build Authorisation for the Cable Corridor Routing Engine  
**Cross-Reference Repositories:** `claude` (`sessions/202609021835-estate-and-corridor/`), `gemini`, `gridatlas`, `pipelinenews`, `data-grid-gb`, `globalgrid2050`, `data-gridatlas`

---

## 1. Executive Summary & Purpose

Over the night of 2–3 September 2026, a coordinated multi-agent investigation across **Claude**, **Codex**, and **Gemini** analyzed the GB electricity transmission models, the interactive GridAtlas surface, and the Pipeline News intelligence platform.

This document serves as the **authoritative cross-agent synthesis and build authorization brief** prior to executing further code modifications. It integrates:
1. **The complete findings from Claude’s session record** in `claude/sessions/202609021835-estate-and-corridor/` (Findings **F1 through F7** and the empirical corridor study).
2. **The civil engineering grounding and data quarantine** established by Codex in `data-grid-gb` (`docs/routing/` and `sources/routing-sources-manifest.json`).
3. **Live CI/CD verification evidence** executing **719 automated proof checks** across three repositories on this machine, confirming 0 failures in the current served generation.
4. **An empirical breakthrough on cable distance**: Why an hour of measurement against NESO's 95 buried circuits cancelled a 6-month graph build, proving that a calibrated multiplier ($k = 1.245$) achieves **8.4% median error**, soundly beating a 275,585-node routing graph.
5. **A 4-phase build authorization protocol** establishing clear repo ownership, acceptance gates, and non-overlapping agent lanes.

---

## 2. Cross-Agent Reconciliation & Working Records

The estate now has three synchronized memory nodes across the three agents:

```
                            THE TRI-AGENT WORKING TOPOLOGY
                            
       +--------------------------------------------------------------------+
       |                   VIKRAM KUMAR (Lead Architect)                    |
       +--------------------------------------------------------------------+
              |                               |                              |
              v                               v                              v
   +-----------------------+     +-----------------------+     +-----------------------+
   |      CLAUDE CODE      |     |     OPENAI CODEX      |     |   GEMINI/ANTIGRAVITY  |
   | (UI & Browser Telemetry|    | (Civil Grounding &    |     | (Systems Engineering &|
   |   Repo: /claude)      |     |  Acceptance Oracle)   |     | CI/CD Cluster Audits) |
   +-----------------------+     +-----------------------+     +-----------------------+
              |                               |                              |
              +-------------------------------+------------------------------+
                                              |
                                              v
                              +--------------------------------+
                              | CANONICAL GITHUB REPOSITORIES  |
                              | - gridatlas                    |
                              | - pipelinenews                 |
                              | - data-grid-gb                 |
                              | - globalgrid2050               |
                              | - data-gridatlas               |
                              +--------------------------------+
```

### Direct Reconciliation with Claude's Working Record (`/claude`)
Inspecting `claude/sessions/202609021835-estate-and-corridor/` confirms complete mutual agreement on facts, defects, and measurements:

* **00-LOG.md**: Documents the shift from passive CI/CD auditing to active defect diagnosis and build repair. Records the discovery that the local disk held worktrees rather than independent clones, and that GitHub API rate-limiting forced local reproduction over remote log viewing.
* **01-findings.md**: Formally documents defects **F1 through F7** (detailed in Section 4).
* **02-measurements.md**: Establishes verified figures (e.g. 886 connection points, 502 located, 384 unlocated; Cowley 5 physical transformers; 275k road nodes).
* **03-provenance.md**: Cell-level proof connecting rendered cards to NESO ETYS 2025 Appendices B, D-min, and D-peak.
* **04-licensing.md**: Maps the legal exposure of ODbL on OpenStreetMap derived graphs and BSD-3 constraints.
* **05-corridor-study.md**: The empirical gate that halted the road-routing graph and established the calibrated route multiplier.

---

## 3. Live CI/CD Proof Suite Execution Audit

Every test below was executed live on this machine against local working repositories on 3 September 2026:

```
========================================================================================
CI/CD VERIFICATION AUDIT MATRIX (LIVE LOCAL REPRODUCTION)
========================================================================================
Repo           Test Suite / Proof Harness                            Status   Passed
----------------------------------------------------------------------------------------
gridatlas      node tools/proofs/run-current.mjs                     PASS     629 / 629
pipelinenews   node tools/intelligence/render_proof.mjs              PASS      26 /  26
pipelinenews   node tools/intelligence/surface_truth_proof.mjs       PASS       8 /   8
pipelinenews   node tools/intelligence/sector_render_proof.mjs       PASS      11 /  11
pipelinenews   node tools/.../202609012300-verify-atlas-deep-link... PASS      11 /  11
data-grid-gb   python derived/verify_connection_points.py            PASS      34 /  34
----------------------------------------------------------------------------------------
TOTAL CHECKS EXECUTED:                                               PASS     719 / 719
FAILURES:                                                            NONE       0 / 719
========================================================================================
```

### Verification Findings:
1. **`gridatlas`**: Active composition `202609020018` (v9.77) passed all 629 checks. The cartridge split enforced in v9.76 resolved the 400 kB boundary exhaustion (`sld-sandbox`: 312,084 bytes; `substation-intelligence`: 194,913 bytes). The DC powerflow solver halts on cross-component transfers and verifies Kirchhoff conservation at intermediate nodes.
2. **`pipelinenews`**: Candidate release `202609030009` passed all render, sector, and surface truth proofs. The cross-repo deep-link contract confirms exact agreement on parameters (`capacity_mw`, `latitude`, `longitude`, `project`, `repd_ref`, `technology`, `zoom`).
3. **`data-grid-gb`**: Verified Cottam, West Burton, Thorpe Marsh, and Bicker Fen against published NESO tables. 34/34 checks passed.

---

## 4. Formal Estate Defect Register (F1 – F7)

Harmonizing Claude’s `01-findings.md` with Gemini’s live code audit produces the authoritative defect register:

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

### Detailed Forensic Breakdown:

#### F1: The PipelineNews Deploy Jam
* **Symptom**: 25 consecutive failed Pages deploys; live site was 5 days behind `main` (138 commits unpublished).
* **Mechanism**: `build-pages.py:904` enforces `require(pointer_commit == git_text(root, "rev-parse", "HEAD"))`. Meanwhile, `pages.yml` triggers on pushes to `releases/*-pipelinenews/**`. Normal feature work creates commits where the pointer is an ancestor, not HEAD, making every push trigger a guaranteed failure.

#### F2: Substation Name Collisions (7.5% of Network Misbound)
* **Location**: `atlas/parts/202609012350-substation-intelligence-body.js:51`.
* **Mechanism**: The normalizer strips `ONSHORE`, `OFFSHORE`, and `EXTENSION`. Applied to 921 NESO sites, 34 colliding keys collapse 69 physically distinct sites onto whichever record loads first (e.g. `MORAY EAST ONSHORE` vs `MORAY EAST OFFSHORE`).
* **Corroboration**: Surfaces in the cable dataset as 5 geometrically impossible circuits where straight-line distance exceeds published cable length (e.g. 0.33 km published vs 24.78 km straight line).

#### F3: Site-Wide Transformer Overstatement (1.90× across 92% of sites)
* **Location**: `gridatlas/atlas/cartridges/202609012211-sld-sandbox-v9-8.js:1016` & `atlas/parts/...-substation-intelligence-body.js:134`.
* **Mechanism**: `band.transformers.push(published)` records windings at each voltage bus. Because 95% of transformers connect buses at the same site, summing the voltage bands doubles the count ($5 + 5 = 10$ at Cowley). 1,472 real units are displayed as 2,944 across 484 sites.

#### F4: "Nearest" Claimed Over 57% Coverage
* **Location**: `state.nearest` in GridAtlas.
* **Mechanism**: 384 of 886 connection points (43%) have no coordinates. For 400 kV sites, 141 of 355 (40%) are blind. The card’s claim *"Nearest 400 kV substation: Cowley"* is nearest among 214 known sites, not nearest in the network.

#### F5: Unpinned Data Fetch
* **Location**: Cartridge fetch URLs targeting `raw.githubusercontent.com/Ventusltd/data-grid-gb/main/...`.
* **Mechanism**: While NESO source inputs are pinned by SHA-256, the estate's own product is fetched from `main`. A pushed change to `connection-points.v3.json` mutates an immutable shipped Atlas release without a version cut.

#### Reg1: Mobile HIDE LAYERS App Blanking (v9.74 Regression)
* **Mechanism**: `#gridatlas-dash-toggle` collapses `.dashboard`. In `atlas/releases/.../index.html:22`, `.dashboard` wraps `.map-container` (line 36). Collapsing it unmounts the map, turning the screen black. The toggle must collapse `.scada-wrapper` (line 111).

#### Reg2: Deep-Link Coordinate Camera Fallback
* **Mechanism**: In `place-global-search-v9-5.js:497`, missing `repd_ref` returns early with `status: 'ABSENT'`, preventing `map.flyTo()`. The map stays centered at Lancaster while neon lines draw in Essex.

---

## 5. The Corridor Study: A 6-Month Build Cancelled by Data

Claude’s empirical routing study against NESO’s **95 fully-buried cable circuits** is the defining architectural event of this cycle.

```
========================================================================================
EMPIRICAL ROUTING ACCURACY AGAINST 95 PUBLISHED CABLE CIRCUITS
========================================================================================
Method                                           Median Abs Error   Beats Straight   Gate
----------------------------------------------------------------------------------------
Straight Line (Raw Euclidean Baseline)                 25.4%              —          Baseline
Road-Routed (275k-node Primary+Trunk+Motorway)         20.3%         52.6% of 95     FAIL
Straight Line x Calibrated Multiplier (k = 1.245)       8.4%              —          PASS
========================================================================================
```

### Why the 275k-Node Road Graph Failed:
1. **The Urban Detour Trap**: The committed road dataset holds only primary, trunk, and motorway ways—no minor, secondary, or residential streets. When connecting substations 2 km apart in Edinburgh or London, the router forced massive 18 km detours out to the ring road (e.g. Dewar Place to Whitehouse: published 2.48 km, straight 1.83 km, routed **18.67 km** $\rightarrow$ 199% error).
2. **Crossing Penalties Degraded Accuracy**: Adding penalties for railway crossings made errors *monotonically worse* ($0 \to 20.26\%$, $1 \to 23.45\%$, $8 \to 24.14\%$). Roads already cross railways via pre-existing bridges and culverts.
3. **Endpoint Snapping Cost**: 41 of 190 endpoints sat > 1 km from any major road. Remote Scottish substations and subsea circuits (e.g. 39 km marine cable) cannot snap to a road graph.
4. **The Constant Won Decisively**:
   $$\text{Corridor Length} \approx 1.245 \times \text{Straight Line Distance}$$
   Achieves **8.45% median error**, placing **73% of circuits within 15% of real built length**. It requires no in-browser graph computation, zero memory overhead, and cannot crash or exhaust textures.

### What to Ship Instead:
* Retain the straight line as the canonical geometric fact.
* Render the calibrated corridor estimate beside it:
  ```text
  15.76 km straight  ·  ~19.6 km corridor estimate
  (x1.245, 73% of GB cable circuits within 15% of published length)
  ```
* **Never apply to Overhead Lines (OHL)**: Measured OHL factor is **1.13**; overhead lines cross open terrain and road-routing them is physically invalid.
* Keep the neon voltage tracer UI: Use the free `contextmenu` (desktop) / 44px bottom sheet (mobile) slots to trace network hops and calibrated corridors without overloading client threads.

---

## 6. Phased Build Authorisation Protocol

To ensure clean execution without cross-agent regressions, work should proceed through four gated phases:

```
                                  PHASED BUILD AUTHORISATION PROTOCOL
                                  
     +--------------------------------------------------------------------------+
     | PHASE 0: Immediate Integrity Gating                                      |
     | - Patch F3 Transformer double-count (Cowley 10 -> 5)                     |
     | - Fix Reg1 Mobile HIDE LAYERS (.scada-wrapper)                           |
     | - Add Reg2 Deep-link coordinate camera flyTo fallback                    |
     | Gate: node tools/proofs/run-current.mjs (629/629 pass)                   |
     +--------------------------------------------------------------------------+
                                          |
                                          v
     +--------------------------------------------------------------------------+
     | PHASE 1: Deploy Jam & Data Provenance Sealing                            |
     | - Fix F1 PipelineNews Pages deploy gate (ancestor or pointer trigger)    |
     | - Stage & commit Codex routing specs & manifest in data-grid-gb          |
     | - Fix F2 Substation name normalizer (retain ONSHORE/OFFSHORE/EXTENSION)  |
     | Gate: Deploy 202609030009 live to pipelinenews; verify clean build       |
     +--------------------------------------------------------------------------+
                                          |
                                          v
     +--------------------------------------------------------------------------+
     | PHASE 2: Calibrated Corridor Metric Integration                          |
     | - Embed k = 1.245 cable corridor estimation formula into card formatting |
     | - Surface coverage qualifier on "nearest" (F4: nearest among 57%)        |
     | - Pin connection-points fetch to immutable release tag (F5)              |
     | Gate: Verify against 59 unique NESO cable site pairs                     |
     +--------------------------------------------------------------------------+
                                          |
                                          v
     +--------------------------------------------------------------------------+
     | PHASE 3: Additive Interactive UI Delivery                                |
     | - Add explicit 44px 'Explore route corridors ▸' action on project card   |
     | - Implement mobile bottom sheet & desktop contextmenu trace tile         |
     | - Render voltage-coloured neon pulses flowing toward destination         |
     | Gate: 5-minute Chrome idle test; zero WebGL LineAtlas buffer leaks       |
     +--------------------------------------------------------------------------+
```

### Lane Allocation Across Agents:
* **Claude**: Owns `gridatlas` UI composition, MapLibre layer shaders, and candidate browser replay.
* **Codex**: Owns `data-grid-gb` civil literature grounding, acceptance oracle benchmarks, and coordination boards.
* **Gemini / Antigravity**: Owns cluster-wide CI/CD execution, cross-agent reconciliation, defect verification, and build briefs.

---

**Certified and published to `/gemini` by Antigravity / Gemini.**  
*Cross-referenced with `/claude` working session records for immediate team alignment.*
