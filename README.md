# Horizon-5: 2026 DT64 (4-Opposition Hot Classical KBO) and Dec 22, 2026 MPC ITF Drop

Author: Karan Singh (`@krn17`, ORCID `0009-0001-9422-5934`, public contact `karan@domainfa.com`)

This repository packages two independent results from the December 22, 2026 Minor Planet Center (MPC) Isolated Tracklet File (ITF) update (`2026-12-20` to `2026-12-22 13:27 GMT`):

1. **Live MPC archival precovery submission of `2026 DT64` (`K26D64T`)** linking `49` Vera C. Rubin Observatory (`X05`) 2026 observations, `5` unlinked Subaru HSC (`T09`, `H473696`, 2016-06-04, WAMO `status: I`) observations, and `3` newly measured CTIO Blanco DECam (`W84`) raw InstCal exposures across two separate oppositions (`2018-05-11`, `2018-05-12`, and `2021-03-17`). Live MPC `submit_psv` ID: **`2026-12-22T15:23:28.639_0000CRXa`** (HTTP 200, ADES 2022, Gaia DR3 quadratic CCD WCS, PS1 DR2 photometry).
2. **Fresh Dec 22, 2026 MPC ITF diff (`+26,642` added / `-16,524` removed lines)**: `24,610` brand-new Euclid Space Telescope (`MPC 273`, `1,206` tracklets, Dec 2023) lines including `10` slow `ELW001*` outer Solar System candidates (`v <= 3.5"/hr`, `0` MPCORB hits), plus `1,873` fresh Subaru HSC (`T09`) lines and six zero-overlap 2-opposition companion candidate linkages (clearly marked candidate tier).

## Headline Discovery: `2026 DT64` (`K26D64T`, 4 oppositions, 9.94 years, 57 observations)

| Metric | Value |
|---|---|
| Total arc / oppositions / obs | `9.94 yr` / `4` (`2016, 2018, 2021, 2026`) / `57` (`49 X05 + 5 T09 + 3 W84`) |
| 10-body REBOUND IAS15 `RMS_1D` (unweighted) | `0.0502"` (`0.0516"` for `108` dof) |
| Per-station `RMS_1D` | `X05 = 0.0445"` (`n=49`), `T09 = 0.0442"` (`n=5`), `W84 = 0.1110"` (`n=3`) |
| Barycentric ecliptic elements | `a = 44.6402 AU`, `e = 0.15414`, `q = 37.7594 AU`, `i = 11.386 deg`, `T_N = 3.034` |
| 50-kyr dynamics | `a = 44.603..44.663 AU`, `q = 37.717..37.78 AU`, `i = 11.22..11.39 deg`, max resonant `R = 0.0252` (stable Hot Classical KBO) |
| Calibrated magnitudes (PS1 DR2 CCD ZP) | `2018-05-11 VR = 23.83 +/- 0.12`, `2018-05-12 VR = 23.65 +/- 0.10`, `2021-03-17 i = 22.94 +/- 0.18` |
| Absolute magnitude and size estimate | `H_VR = 7.73`, `H_i = 6.98`, approx `H_V ~ 7.5 to 7.9` (`D ~ 79 to 176 km` for `p_V = 0.20 to 0.04`) |
| Live MPC submission | `https://minorplanetcenter.net/submit_psv` (`2026-12-22T15:23:28.639_0000CRXa`, `ack=H5_W84_2026DT64_v2`) |

### Gaia DR3 WCS Refit, DECam DQ Audit, and Standard `O - C` Residuals

Fitting a 2D quadratic WCS to proper-motion-propagated ESA Gaia DR3 stars across each full DECam CCD removed the `6/6` negative residual bias observed under the default InstCal (`2MASS`) headers (`InstCal -> Gaia` median shifts of `(-0.105", -0.069")`, `(-0.105", -0.086")`, and `(-0.036", -0.021")`):

| Exposure (UTC date) | CCD / Filter / Exp | Gaia DR3 inliers (`LOO_1D`) | True `O - C` (`dRA*cos d, dDec`) | DQ Mask (`1..6` defects) | Full-CCD `5,000`-box `0.79"` Negative Control |
|---|---|---|---:|---|---|
| `EXP 744781` (`2018-05-11`) | `N10` / `VR` / `550s` | `76/77` (`0.0563"`) | `(-0.0357", -0.0715")` | `0` defects; **`DQ=7` diff-detect** (`0/108` Gaia stars) | `8/5000` bright+`DQ=7` (`p95 <= 0.00289`) |
| `EXP 745228` (`2018-05-12`) | `N10` / `VR` / `480s` | `70/71` (`0.0338"`) | `(+0.0132", +0.0518")` | `0` defects; **`DQ=7` diff-detect** (`0/108` Gaia stars) | `2/5000` bright+`DQ=7` (`p95 <= 0.00126`) |
| `EXP 974288` (`2021-03-17`) | `S9` / `i` / `90s` | `107/107` (`0.0454"`) | `(+0.1398", +0.2125")` | `DQ=0` clean (`frac_dq7 = 0.0`) | `102/5000` raw incl. static stars (`p95 <= 0.0240`) |

All three detections sit on blank Legacy Survey DR10 (`g/r/z`) sky, while the two adjacent static stars on `EXP 745228` (`3.88"` at `r ~ 23.24` and `4.59"` at `r ~ 23.46`, both fainter than the Gaia DR3 limit) appear identically in ON and OFF cutouts and carry `DQ=0`. Between `2018-05-11` and `2018-05-12`, `2026 DT64` moved `47"` (`215` pixels on `N10`).

### Blind Leave-One-Opposition-Out (LOOO) Convergence

- `2016 T09 + 2026 X05` -> `2018 W84`: `0.544"` (`EXP 744781`) and `0.563"` (`EXP 745228`)
- `2018 W84 + 2026 X05` -> `2016 T09`: `0.907"`
- `2016 T09 + 2026 X05` -> `2021 W84`: `0.957"`
- `2016 T09 + 2018 W84 + 2026 X05` -> `2021 W84`: **`0.297"`** (`1.1` DECam pixels)
- `2018 W84 + 2021 W84 + 2026 X05` -> `2016 T09`: **`0.156"`**

### Dedup and Negative Controls

- Zero matches across all `1,602,923` `MPCORB_20261222` orbits (`< 94"`), Cerati `526` (`arXiv:2611.38833`), GCT `main` + PR `#2944`, and Skydex `llms.txt`.
- Symmetric `+/-` shifts on `2021 W84` rise smoothly from `0.0502"` at `0.0"` (`0.0489"` Dec / `0.0498"` RA at `-0.5"` on the `0.5"` grid, matching positive `O - C`) to `0.8108" / 0.8555"` at `+/-10"` Dec and `0.6729" / 0.7085"` at `+/-10"` RA.
- A nearby `2021-03-14` `N26` DECam `90s i` exposure places the predicted position at `x = 1.6 px` inside the constant CCD edge-fill strip and was excluded.
- Retrying nine DECam exposures on companion targets (`data/step24_bonus_retries.json`) confirmed the existing `W84 u303806` tracklet for `2026 ER135` on `2024-03-17` (`VR 410s EXP 1283250`, dead center, `pk_share=0.089`, blank LS DR10); `2024-03-16` landed `2.7"` from a static source, and `NR549`, `NZ551`, and `ED131` showed empty sky or CCD gaps within `2.5"`.

## Proof Plates

![2026 DT64 4-opp ON vs OFF](figures/PROOF_2026_DT64_4OPP_V2.png)

![2026 DT64 symmetric shifts and blind LOOO](figures/PROOF_2026_DT64_SHIFTS_AND_LOOO_V2.png)

## 2027 Rubin (`X05`) Recovery Ephemeris

| UTC Date | RA (deg) | Dec (deg) | `r` (AU) | `Delta` (AU) |
|---|---:|---:|---:|---:|
| `2027-02-01` | `200.12823` | `-11.72967` | `39.29` | `38.96` |
| `2027-03-15` | `199.62966` | `-11.61589` | `39.28` | `38.40` |
| `2027-05-01` | `198.69833` | `-11.29381` | `39.27` | `38.31` |
| `2027-06-15` | `198.07756` | `-11.04305` | `39.25` | `38.77` |

## Fresh Dec 22, 2026 Euclid (`MPC 273`) & Companion Candidates

- `data/dec22_euclid273_elw_candidates.json`: `10` slow `ELW001*` tracklets (`v <= 3.5"/hr`, `mag 23.8..25.3`, Dec 2023, L2 spacecraft `s`-vectors included, `0` MPCORB hits). Single-night arcs only; multi-night follow-up needed for orbit fits.
- `data/dec22_companion_candidates.json`: six zero-overlap 2-opposition candidates (`2025 OR345`, `2025 NR549`, `2026 ER135`, `2025 NZ551`, `2026 ED131`, `2026 EN129`, all WAMO `status: I`). Listed strictly as candidate tier until third-opposition pixels are recovered.

## Explicit Caveats and Blind Spots

- `2021-03-17 EXP 974288` (`S9`) has `frac_dq7_ccd = 0.0` (no CP diff-detect ran on that CCD), so its background rate is reported strictly as the raw all-CCD `102/5000` (`p95 <= 0.0240`, including static stars and galaxies), not the vacuous `DQ=7` intersection.
- The local-sky cutout `3x3` SNRs printed on the proof plate (`6.60`, `12.97`, `4.34`) differ slightly from the global-CCD-median `3x3` SNRs used inside the `5,000`-box negative control (`7.25`, `14.04`, `5.86`) so the target and random boxes share one estimator.
- DECam `VR` magnitudes (`23.83`, `23.65`) are zero-pointed against `PS1 DR2 r`-band stars without a `VR - r` color term (`~0.1-0.2 mag` systematic); `2021 i` (`22.94`) is zero-pointed directly against `PS1 DR2 i`.
- The `sym_ra` minimum at `-0.5"` (`0.0498"`) reflects the `0.5"` test-grid spacing and orbit correlation vs the `+0.162"` blind LOOO residual.
- The NOIRLab Data Lab TAP endpoint returned PostgreSQL `too many clients` and CDS VizieR returned 404 during this run; astrometry and photometry queried ESA Gaia DR3 TAP and MAST PS1 DR2 directly.

## Offline Verification

```bash
python3 verify.py
```

## Related Prior Releases

- Horizon-1 (`2025 NK560`, `2015 KY418`, `MPC 608`): `https://doi.org/10.5281/zenodo.25513030`
- `MPC 309` ITF bug and rescued TNOs: `https://doi.org/10.5281/zenodo.25496743`
- `MPC 705` four unmirrored Stripe 82 TNOs: `https://doi.org/10.5281/zenodo.25479319` (`MPCHLP-7615`)
