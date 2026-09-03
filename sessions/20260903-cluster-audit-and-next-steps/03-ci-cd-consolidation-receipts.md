# CI/CD Consolidation Receipts

**Execution Timestamp:** 2026-09-03 01:25 BST  
**Execution Environment:** Windows PowerShell (Local Machine)  
**Authentication Status:** Local execution (GitHub Actions API is unauthenticated; local reproduction used as ground truth).

---

## 1. Automated Gate Summary

```
========================================================================================
AUTOMATED CI/CD VERIFICATION AUDIT MATRIX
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

---

## 2. Detailed Harness Receipts

### `gridatlas` (`run-current.mjs`)
* **Composition Evaluated**: `202609020018` (v9.77)
* **Cartridges Verified**:
  - `streaming-parquet-bridge` (`202608301825`)
  - `uk-gazetteer-flyto` (`202609011141`)
  - `sld-sandbox` (`202609020018`): 312,084 bytes (clean under 400 kB boundary)
  - `substation-intelligence` (`202609020018`): 194,913 bytes
* **Results**:
  - 629 / 629 automated checks passed.
  - Kirchhoff conservation at intermediate nodes verified.
  - DC powerflow solver halts on cross-component transfers.

### `pipelinenews`
* **Release Evaluated**: `202609030009-pipelinenews`
* **Proof Receipts**:
  - `render_proof.mjs`: 26 / 26 passed.
  - `surface_truth_proof.mjs`: 8 / 8 passed.
  - `sector_render_proof.mjs`: 11 / 11 passed.
  - `verify-atlas-deep-link-contract.mjs`: 11 / 11 passed.
* **Deep Link Contract Parameters**:
  - `capacity_mw`, `latitude`, `longitude`, `project`, `repd_ref`, `technology`, `zoom`.

### `data-grid-gb`
* **Harness Evaluated**: `derived/verify_connection_points.py`
* **Results**:
  - 34 / 34 checks passed.
  - Verified Cottam, West Burton, Thorpe Marsh, and Bicker Fen envelopes against NESO published tables.
