#!/usr/bin/env python3
"""
Independent Multi-Agent Claims Verification Script
Computes directly from raw json files in data-grid-gb, pipelinenews, and gridatlas.
Zero external dependencies, standard library only.
"""

import json
import math
import os
import re
from collections import Counter, defaultdict

GITHUB = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
GRID_GB = os.path.join(GITHUB, "data-grid-gb")
GRIDATLAS = os.path.join(GITHUB, "gridatlas")
PIPELINENEWS = os.path.join(GITHUB, "pipelinenews")

def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371.0088  # Earth radius in km
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def run_audit():
    print("=" * 80)
    print("INDEPENDENT MULTI-AGENT CLAIMS VERIFICATION (DATA AUDIT)")
    print("=" * 80)

    net_path = os.path.join(GRID_GB, "derived", "gb-transmission-network.v1.json")
    cp_path = os.path.join(GRID_GB, "derived", "connection-points.v3.json")

    if not os.path.exists(net_path) or not os.path.exists(cp_path):
        print(f"ERROR: Missing derived data files in {GRID_GB}/derived/")
        return

    with open(net_path, encoding="utf-8") as f:
        net = json.load(f)
    with open(cp_path, encoding="utf-8") as f:
        cp = json.load(f)

    # 1. COWLEY
    print("\n[1] COWLEY SUBSTATION CLAIMS")
    cowl_cp = [p for p in cp["connection_points"] if p.get("site_code") == "COWL"][0]
    print(f"  Site Name: {cowl_cp['name']} (Code: {cowl_cp['site_code']})")
    print(f"  Owner: {cowl_cp['transmission_owner']}, Declared Voltages: {cowl_cp['voltages_kv']}")
    print(f"  Published Circuits: {cowl_cp['circuits']}")
    print(f"  Published Transformers: {cowl_cp['transformers']} (CARD CLAIM: 10)")
    print(f"  Winter MVA: {cowl_cp['circuit_winter_rating_mva']['min']} - {cowl_cp['circuit_winter_rating_mva']['max']} MVA")
    print(f"  Planned Changes: {cowl_cp['planned_changes']} across years {cowl_cp['planned_change_years']}")

    fc_132 = cowl_cp["fault_current_by_voltage"]["132"]["peak"]
    fc_400 = cowl_cp["fault_current_by_voltage"]["400"]["peak"]
    peak_rows = fc_132["scenarios"] + fc_400["scenarios"]
    peak_buses = set(fc_132["locations"] + fc_400["locations"])
    min_break = min(fc_132["metrics"]["three_phase_rms_break_current_ka"]["min"], fc_400["metrics"]["three_phase_rms_break_current_ka"]["min"])
    max_break = max(fc_132["metrics"]["three_phase_rms_break_current_ka"]["max"], fc_400["metrics"]["three_phase_rms_break_current_ka"]["max"])
    print(f"  Peak Fault Rows: {peak_rows} across {len(peak_buses)} buses ({sorted(list(peak_buses))})")
    print(f"  RMS Break Current: {min_break:.1f} - {max_break:.1f} kA (Exact: {min_break} to {max_break} kA)")

    node_to_site = {n["node"]: n["site_code"] for n in net["nodes"]}
    node_to_kv = {n["node"]: n["voltage_kv"] for n in net["nodes"]}

    cowl_xfmrs = [t for t in net["transformers"] if node_to_site.get(t["node_1"]) == "COWL" or node_to_site.get(t["node_2"]) == "COWL"]
    print(f"  Physical Transformers in Network Model at Cowley: {len(cowl_xfmrs)}")
    for t in cowl_xfmrs:
        print(f"    {t['node_1']} ({node_to_kv.get(t['node_1'])}kV) <-> {t['node_2']} ({node_to_kv.get(t['node_2'])}kV): {t['rating_mva']} MVA")

    # 2. TRANSFORMER DOUBLE COUNT
    print("\n[2] ESTATE-WIDE TRANSFORMER COUNT AUDIT (CLAIM F3)")
    total_transformers = net["transformers"]
    intra_site = sum(1 for t in total_transformers if node_to_site.get(t["node_1"]) == node_to_site.get(t["node_2"]))
    
    site_physical_xfmr = defaultdict(list)
    for t in total_transformers:
        s1 = node_to_site.get(t["node_1"])
        s2 = node_to_site.get(t["node_2"])
        if s1 == s2:
            site_physical_xfmr[s1].append(t)
        else:
            site_physical_xfmr[s1].append(t)
            site_physical_xfmr[s2].append(t)

    sites_with_xfmrs = [p for p in cp["connection_points"] if p["transformers"] > 0 or len(site_physical_xfmr[p["site_code"]]) > 0]
    inflated_sites = []
    sum_physical = sum(len(site_physical_xfmr[p["site_code"]]) for p in sites_with_xfmrs)
    sum_displayed = sum(p["transformers"] for p in sites_with_xfmrs)

    for p in sites_with_xfmrs:
        code = p["site_code"]
        phys = len(site_physical_xfmr[code])
        disp = p["transformers"]
        if disp > phys:
            inflated_sites.append((code, p["name"], phys, disp))

    print(f"  Total physical transformers in gb-transmission-network: {len(total_transformers)}")
    print(f"  Intra-site transformers (both windings at same site): {intra_site} ({intra_site/len(total_transformers)*100:.2f}%)")
    print(f"  Sites with transformers: {len(sites_with_xfmrs)}")
    print(f"  Sites where displayed count > physical units: {len(inflated_sites)} ({len(inflated_sites)/len(sites_with_xfmrs)*100:.2f}%)")
    print(f"  Total sum of displayed transformer presences: {sum_displayed}")
    print(f"  Total sum of physical transformer presences: {sum_physical} (Overstatement ratio: {sum_displayed/sum_physical:.2f}x)")

    # 3. NAME NORMALISATION COLLISIONS
    print("\n[3] SUBSTATION NAME NORMALISATION COLLISIONS (CLAIM F2)")
    NOISE_RE = re.compile(r'\b(SUBSTATION|SUB STATION|SUBSTN|GRID|SUPPLY|POINT|GSP|NATIONAL|POWER|STATION|WIND|FARM|WINDFARM|OFFSHORE|ONSHORE|EXTENSION|400KV|275KV|132KV|66KV|33KV|11KV|NGET|SSE|SP|SHE)\b', re.IGNORECASE)
    def normalise(name):
        s = re.sub(r'[^A-Z0-9 ]', ' ', str(name or '').upper())
        return ' '.join(NOISE_RE.sub(' ', s).split())

    raw_site_names = set(p["name"] for p in cp["connection_points"])
    norm_to_names = defaultdict(set)
    for p in cp["connection_points"]:
        norm_to_names[normalise(p["name"])].add(p["name"])

    colliding = {k: v for k, v in norm_to_names.items() if len(v) > 1}
    total_colliding = sum(len(v) for v in colliding.values())
    print(f"  Total distinct site names in connection-points: {len(raw_site_names)}")
    print(f"  Total distinct normalized keys: {len(norm_to_names)}")
    print(f"  Colliding keys (mapped to 2+ distinct original sites): {len(colliding)}")
    print(f"  Sites swallowed inside colliding keys: {total_colliding} ({total_colliding/len(raw_site_names)*100:.2f}% of network)")

    # 4. GEOCODING COVERAGE
    print("\n[4] CONNECTION POINTS GEOCODING COVERAGE (CLAIM F4)")
    total_pts = len(cp["connection_points"])
    located = [p for p in cp["connection_points"] if p.get("location") and p["location"].get("lat") is not None]
    print(f"  Total connection points: {total_pts}")
    print(f"  Located points (with coordinates): {len(located)} ({len(located)/total_pts*100:.2f}%)")
    print(f"  Unlocated points (blind to nearest-search): {total_pts - len(located)} ({(total_pts - len(located))/total_pts*100:.2f}%)")

    # 5. CABLE CIRCUITS BENCHMARK
    print("\n[5] THE 95 CABLE CIRCUITS BENCHMARK & MULTIPLIER K=1.245")
    site_locs = {p["site_code"]: (p["location"]["lat"], p["location"]["lon"]) for p in cp["connection_points"] if p.get("location") and p["location"].get("lat") is not None}
    cable_candidates = []
    for c in net["circuits"]:
        cable_km = c.get("cable_km")
        s1 = node_to_site.get(c["node_1"])
        s2 = node_to_site.get(c["node_2"])
        if s1 != s2 and cable_km and float(cable_km) > 0 and (c.get("ohl_km") or 0) == 0:
            if s1 in site_locs and s2 in site_locs:
                lat1, lon1 = site_locs[s1]
                lat2, lon2 = site_locs[s2]
                cable_candidates.append({
                    "s1": s1, "s2": s2,
                    "cable_km": float(cable_km),
                    "straight_km": haversine_km(lat1, lon1, lat2, lon2)
                })

    print(f"  Total fully-buried cable circuits with known endpoint coordinates: {len(cable_candidates)}")
    impossible = [c for c in cable_candidates if c["straight_km"] > c["cable_km"]]
    print(f"  Geometrically impossible circuits (straight > published): {len(impossible)}")
    
    raw_errs = sorted([abs(c["straight_km"] - c["cable_km"]) / c["cable_km"] * 100 for c in cable_candidates])
    k_errs = sorted([abs(c["straight_km"] * 1.245 - c["cable_km"]) / c["cable_km"] * 100 for c in cable_candidates])
    print(f"  Raw straight-line median absolute error: {raw_errs[len(raw_errs)//2]:.2f}%")
    print(f"  Straight line * 1.245 median absolute error: {k_errs[len(k_errs)//2]:.2f}%")
    print(f"  Circuits within 15% error with k=1.245: {sum(1 for e in k_errs if e <= 15)/len(k_errs)*100:.1f}%")

    # 6. WIDER FLEET VERIFICATION
    print("\n[6] PIPELINENEWS WIDER FLEET REPD REFERENCE VERIFICATION")
    wf_file = os.path.join(PIPELINENEWS, "releases", "202609030009-pipelinenews", "data", "202609030009-wider-fleet.json")
    if os.path.exists(wf_file):
        with open(wf_file, encoding="utf-8") as f:
            wf = json.load(f)
        resolved = [r for r in wf if r.get("ref")]
        print(f"  Total wider fleet projects in 202609030009: {len(wf)}")
        print(f"  Projects with resolved REPD reference: {len(resolved)} ({len(resolved)/len(wf)*100:.2f}%)")
        rainham = [r for r in wf if "Rainham Phase II" in r.get("n", "")]
        if rainham:
            print(f"  Rainham Phase II: ref={rainham[0].get('ref')}, ll={rainham[0].get('ll')}")

    print("\n" + "=" * 80)
    print("AUDIT COMPLETE")
    print("=" * 80)

if __name__ == "__main__":
    run_audit()
