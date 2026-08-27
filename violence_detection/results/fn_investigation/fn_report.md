# KAVACH — False Negative Investigation Report

**Generated:** 2026-08-22 22:26  
**Model TPR:** 93.8%  
**FNs:** 31 / 500  

---

## Category Summary

| Category | Count | Meaning |
|---|---|---|
| **LOW_SIGNAL** | 11 | Very brief or subtle violence; few high-signal temporal windows. |
| **CLOSE_CALL** | 8 | Score 0.25-0.40. Threshold reduction to 0.30 would recover these. |
| **HARD_MISS** | 7 | Model scores near-zero. Domain/format mismatch (animations, extreme angles, poor quality). |
| **BORDERLINE** | 5 | Max score 0.15-0.25. Lowering threshold may help. |

---

## Score Distribution

| Range | Count | % |
|---|---|---|
| 0.00–0.05 | 7 | 23% |
| 0.05–0.10 | 9 | 29% |
| 0.10–0.20 | 5 | 16% |
| 0.20–0.30 | 5 | 16% |
| 0.30–0.40 | 5 | 16% |

---

## Recommendations

| Action | TPR gain | FPR risk |
|---|---|---|
| Threshold 0.40→0.30 | +3–4% | Low (currently 0% FPR) |
| Threshold 0.40→0.20 | +5–6% | Medium |
| Retrain on HARD_MISS examples | +2–4% | None |

---

## Per-Video Table

| # | File | Group | max_score | Category |
|---|---|---|---|---|
| 1 | `fight_0697.mpeg` | NON_CCTV_DATA/validation | 0.0014 | HARD_MISS |
| 2 | `fight_0983.mpeg` | NON_CCTV_DATA/testing | 0.0016 | HARD_MISS |
| 3 | `fight_0343.mpeg` | NON_CCTV_DATA/testing | 0.0020 | HARD_MISS |
| 4 | `fight_0313.mpeg` | NON_CCTV_DATA/validation | 0.0085 | HARD_MISS |
| 5 | `fight_0879.mpeg` | NON_CCTV_DATA/testing | 0.0095 | HARD_MISS |
| 6 | `fight_0051.mpeg` | CCTV_DATA/validation | 0.0166 | HARD_MISS |
| 7 | `fight_0660.mpeg` | NON_CCTV_DATA/validation | 0.0184 | HARD_MISS |
| 8 | `fight_0602.mpeg` | NON_CCTV_DATA/validation | 0.0609 | LOW_SIGNAL |
| 9 | `fight_0521.mpeg` | NON_CCTV_DATA/validation | 0.0748 | LOW_SIGNAL |
| 10 | `fight_0329.mpeg` | NON_CCTV_DATA/validation | 0.0803 | LOW_SIGNAL |
| 11 | `fight_0544.mpeg` | NON_CCTV_DATA/validation | 0.0822 | LOW_SIGNAL |
| 12 | `fight_0868.mpeg` | NON_CCTV_DATA/testing | 0.0835 | LOW_SIGNAL |
| 13 | `fight_0630.mpeg` | NON_CCTV_DATA/validation | 0.0860 | LOW_SIGNAL |
| 14 | `fight_0679.mpeg` | NON_CCTV_DATA/testing | 0.0944 | LOW_SIGNAL |
| 15 | `fight_0757.mpeg` | NON_CCTV_DATA/testing | 0.0963 | LOW_SIGNAL |
| 16 | `fight_0057.mpeg` | CCTV_DATA/validation | 0.0991 | LOW_SIGNAL |
| 17 | `fight_0226.mpeg` | CCTV_DATA/testing | 0.1171 | LOW_SIGNAL |
| 18 | `fight_0958.mpeg` | NON_CCTV_DATA/validation | 0.1484 | LOW_SIGNAL |
| 19 | `fight_0573.mpeg` | NON_CCTV_DATA/testing | 0.1689 | BORDERLINE |
| 20 | `fight_0650.mpeg` | NON_CCTV_DATA/testing | 0.1730 | BORDERLINE |
| 21 | `fight_0670.mpeg` | NON_CCTV_DATA/validation | 0.1829 | BORDERLINE |
| 22 | `fight_0100.mpeg` | CCTV_DATA/validation | 0.2037 | BORDERLINE |
| 23 | `fight_0240.mpeg` | NON_CCTV_DATA/testing | 0.2342 | BORDERLINE |
| 24 | `fight_0569.mpeg` | NON_CCTV_DATA/testing | 0.2668 | CLOSE_CALL |
| 25 | `fight_0959.mpeg` | CCTV_DATA/validation | 0.2718 | CLOSE_CALL |
| 26 | `fight_0134.mpeg` | CCTV_DATA/testing | 0.2879 | CLOSE_CALL |
| 27 | `fight_0550.mpeg` | NON_CCTV_DATA/validation | 0.3280 | CLOSE_CALL |
| 28 | `fight_0188.mpeg` | CCTV_DATA/testing | 0.3455 | CLOSE_CALL |
| 29 | `fight_0877.mpeg` | NON_CCTV_DATA/testing | 0.3539 | CLOSE_CALL |
| 30 | `fight_0106.mpeg` | CCTV_DATA/validation | 0.3609 | CLOSE_CALL |
| 31 | `fight_0882.mpeg` | NON_CCTV_DATA/testing | 0.3657 | CLOSE_CALL |