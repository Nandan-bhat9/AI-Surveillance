# KAVACH — Threshold Sweep Report

**Generated:** 2026-08-22 22:52  
**Violence videos evaluated:** 500  
**Non-violence clips for FPR:** 6  
**Current threshold:** 0.40  
**Best threshold (F1-proxy):** 0.05  

---

## Results Table

| Threshold | TPR | FPR | TP | FP | F1-proxy |
|---|---|---|---|---|---|
| **0.05** | 98.6% | 0.0% | 493 | 0 | 0.9930 ← best |
| **0.10** | 96.8% | 0.0% | 484 | 0 | 0.9837 |
| **0.15** | 96.4% | 0.0% | 482 | 0 | 0.9817 |
| **0.20** | 95.8% | 0.0% | 479 | 0 | 0.9785 |
| **0.25** | 95.4% | 0.0% | 477 | 0 | 0.9765 |
| **0.30** | 94.8% | 0.0% | 474 | 0 | 0.9733 |
| **0.35** | 94.4% | 0.0% | 472 | 0 | 0.9712 |
| **0.40** | 93.8% | 0.0% | 469 | 0 | 0.9680 ← current |
| **0.45** | 93.8% | 0.0% | 469 | 0 | 0.9680 |
| **0.50** | 93.2% | 0.0% | 466 | 0 | 0.9648 |

---

## Non-violence clip scores (FPR baseline)

| Clip | max_violence_score |
|---|---|
| `normal.mp4` | 0.0047 |
| `edge_concert_crowd.mp4` | 0.0213 |
| `normal_crowd.mp4` | 0.0186 |
| `normal_park.mp4` | 0.0146 |
| `normal_street_walk.mp4` | 0.0002 |
| `normal_traffic.mp4` | 0.0044 |

---

## Recommendation

Lower threshold from **0.40 → 0.05** to recover close-call FNs.
This improves TPR by ~4.8pp
with FPR impact of 0.0% on the non-violence test clips.