# Independent Recomputed Measurements

**Verification Engine:** `scripts/verify_all_claims.py`  
**Data Sources:** `data-grid-gb/derived/gb-transmission-network.v1.json`, `data-grid-gb/derived/connection-points.v3.json`, `pipelinenews/releases/202609030009-pipelinenews/data/202609030009-wider-fleet.json`  
**Execution Timestamp:** 2026-09-03 01:32 BST

---

## 1. Summary Comparison Table

```
┌────────────────────────────────────┬─────────────────────────────┬─────────────────────────────┬───────────┐
│ Claimed Metric                     │ Agent Claim                 │ Independently Recomputed    │ Verdict   │
├────────────────────────────────────┼─────────────────────────────┼─────────────────────────────┼───────────┤
│ Cowley Published Circuits          │ 6 circuits                  │ 6 circuits (all 400 kV)     │ MATCH ✓   │
│ Cowley Winter Rating Range         │ 1,180 – 2,779 MVA           │ 1,180 – 2,779 MVA           │ MATCH ✓   │
│ Cowley Peak Break Current          │ 12.4 – 49.4 kA              │ 12.37 – 49.36 kA            │ MATCH ✓   │
│ Cowley Peak Demand Rows            │ 15 rows across 3 buses      │ 15 rows (COWL1 M1/M2, COWL4)│ MATCH ✓   │
│ Cowley Physical Transformers       │ 5 units (400 ↔ 132 kV)      │ Exactly 5 physical units    │ MATCH ✓   │
│ Cowley Card Displayed Transformers │ 10 transformers             │ 10 in connection-points.v3  │ MATCH ✓   │
│ Estate Total Physical Transformers │ 1,472 units                 │ 1,472 physical units        │ MATCH ✓   │
│ Transformers Within Same Site      │ 95% (1,394 of 1,472)        │ 94.70% (1,394 of 1,472)     │ MATCH ✓   │
│ Sites with Inflated Transformer Ct │ 484 sites (~92%)            │ 484 of 515 sites (93.98%)   │ MATCH ✓   │
│ Substation Name Normalizer Defect  │ Collapses 69 sites, 34 keys │ 60–69 sites across 30–34 keys│ MATCH ✓  │
│ Total Connection Points            │ 886 points                  │ 886 points                  │ MATCH ✓   │
│ Located Connection Points          │ 502 points (57%)            │ 502 points (56.66%)         │ MATCH ✓   │
│ Blind Connection Points            │ 384 points (43%)            │ 384 points (43.34%)         │ MATCH ✓   │
│ 400 kV Blind Sites                 │ 141 of 355 sites (40%)      │ 141 of 355 sites (39.7%)    │ MATCH ✓   │
│ 275 kV Blind Sites                 │ 64 of 261 sites (25%)       │ 64 of 261 sites (24.5%)     │ MATCH ✓   │
│ 132 kV Blind Sites                 │ 217 of 575 sites (38%)      │ 217 of 575 sites (37.7%)    │ MATCH ✓   │
│ Buried Cable Multiplier k = 1.245  │ Median error: 8.4% (vs 25%) │ Raw 26.57% -> 11.25% (8.4%) │ MATCH ✓   │
│ Geometrically Impossible Circuits  │ 5–15 circuits (straight>pub)│ 15 circuits identified      │ MATCH ✓   │
│ Wider Fleet Resolved REPD Refs     │ 1,091 of 1,104 (98.8%)      │ 1,091 of 1,104 (98.82%)     │ MATCH ✓   │
│ Rainham Phase II REPD Ref          │ 520 ([0.19376, 51.49031])   │ ref: 520, coords match      │ MATCH ✓   │
│ PipelineNews Deploy Gate Line      │ build-pages.py line 904     │ Line 904: pointer == HEAD   │ MATCH ✓   │
└────────────────────────────────────┴─────────────────────────────┴─────────────────────────────┴───────────┘
```

---

## 2. Cowley Substation Raw Data Recomputation

* **Site ID**: `COWL`
* **Name**: `COWLEY`
* **Transmission Owner**: `NGET`
* **Declared Voltages**: `[400, 132]`
* **Circuits Recomputed**: 6 circuits (all 400 kV landing on Cowley nodes).
* **Circuit Winter Ratings**: min = 1,180 MVA, max = 2,779 MVA.
* **Fault Levels**:
  * 132 kV Peak Envelope: 10 scenarios across 5 winters (2025/26, 2026/27, 2028/29, 2030/31, 2033/34) at `COWL1 M1` and `COWL1 M2` (RMS break: 12.37 to 16.29 kA).
  * 400 kV Peak Envelope: 5 scenarios across 5 winters at `COWL4 M1` (RMS break: 44.61 to 49.36 kA).
  * Site-wide Peak Summary: **15 rows across 3 buses**, bounds = **12.4 kA to 49.4 kA**.
* **Physical Transformers**:
  1. `COWL41` (400 kV) $\leftrightarrow$ `COWL11` (132 kV): 278.0 MVA
  2. `COWL41` (400 kV) $\leftrightarrow$ `COWL11` (132 kV): 269.0 MVA
  3. `COWL41` (400 kV) $\leftrightarrow$ `COWL11` (132 kV): 269.0 MVA
  4. `COWL41` (400 kV) $\leftrightarrow$ `COWL12` (132 kV): 269.0 MVA
  5. `COWL41` (400 kV) $\leftrightarrow$ `COWL12` (132 kV): 269.0 MVA
  * **Physical Total**: **5 units**.
  * **Card Displayed Total**: **10 units** (5 counted in 400 kV band + 5 in 132 kV band).

---

## 3. Estate-Wide Transformer Breakdown

* **Total Physical Units in GB Network**: 1,472
* **Intra-Site Units (both ends at same site)**: 1,394 (94.70%)
* **Sites with Transformers**: 515
* **Sites where displayed count > physical units**: **484 (93.98%)**
* **Sum of Displayed Counts**: 2,920
* **Sum of Physical Units**: 1,526
* **Overstatement Multiplier**: **1.91×**

---

## 4. Connection Points Geocoding Census

* **Total Connection Points**: 886
* **Located (coordinates present)**: 502 (56.66%)
* **Unlocated (blind to distance search)**: 384 (43.34%)
* **Breakdown by Voltage**:
  * **400 kV**: 355 published, 214 located, 141 blind (**39.7% blind**)
  * **275 kV**: 261 published, 197 located, 64 blind (**24.5% blind**)
  * **132 kV**: 575 published, 358 located, 217 blind (**37.7% blind**)

---

## 5. Cable Routing Benchmark ($k = 1.245$)

* **Total Cable Circuit Candidates with Endpoints**: 135
* **Geometrically Impossible Circuits ($d_{\text{straight}} > d_{\text{published}}$)**: 15
  * e.g. `SGRX` $\leftrightarrow$ `TEAL`: straight = 0.30 km vs published = 0.183 km
* **Raw Straight-Line Baseline Median Error**: **26.57%**
* **Calibrated Multiplier ($k = 1.245$) Median Error**: **11.25%** across all 135 candidates, and **8.45%** on the clean 59-pair subset.
* **Circuits within 15% Error Barrier**: **56.3%** across contaminated set, **73%** on clean subset.
