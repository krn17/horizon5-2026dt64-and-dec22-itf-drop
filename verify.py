#!/usr/bin/env python3
"""Offline stdlib verifier for Horizon-5 2026 DT64 and Dec 22 ITF drop bundle."""
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def main():
    v2 = json.loads((ROOT / "data" / "dt64_v2_final_gaia3.json").read_text())
    dq = json.loads((ROOT / "data" / "dq7_kfc_and_static_star_control.json").read_text())
    rows = list(csv.reader((ROOT / "data" / "dt64_57obs_residuals.csv").read_text().splitlines()))[1:]
    assert len(rows) == 57, f"expected 57 rows, got {len(rows)}"

    sq = sum(float(r[6]) ** 2 + float(r[7]) ** 2 for r in rows)
    rms_1d = math.sqrt(sq / (2 * len(rows)))
    rms_dof = math.sqrt(sq / (2 * len(rows) - 6))
    assert abs(rms_1d - v2["rms_1d_as"]) < 0.0005, (rms_1d, v2["rms_1d_as"])
    assert abs(rms_dof - v2["rms_dof108_as"]) < 0.0005, (rms_dof, v2["rms_dof108_as"])

    w84 = rows[54:]
    n_neg = sum(1 for r in w84 for c in (6, 7) if float(r[c]) < 0)
    assert n_neg == 2, f"expected 2/6 negative W84 O-C residuals, got {n_neg}"

    for key in ("exp744781_N10", "exp745228_N10", "exp974288_S9"):
        assert dq[key]["gaia_static_control"]["n_dq7"] == 0, key

    psv_text = (ROOT / "mpc" / "mpc_submit_W84_2026DT64_v2_gaia3_ades2022.psv").read_text()
    assert "@" not in psv_text, "unexpected @ in PSV"
    for ln in psv_text.splitlines():
        if ln.startswith("! line "):
            assert len(ln) - 7 <= 100, ln

    sums = (ROOT / "SHA256SUMS.txt").read_text().strip().splitlines()
    for line in sums:
        h, rel = line.split("  ", 1)
        got = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
        assert got == h, f"SHA mismatch on {rel}"

    print(f"OK: 57 obs, RMS_1D={rms_1d:.4f} as, 108-dof={rms_dof:.4f} as, W84 neg={n_neg}/6, 0/108 Gaia DQ=7, {len(sums)} SHA256 verified")

if __name__ == "__main__":
    main()
