# 🧠 Helix Neural Index: The Research Brain

This index maps every major breakthrough Helix has identified to its specific impact on **NeuroVector**. 

---

## 🏗️ Core Architecture & Alignment
| Breakthrough | Source | Date Found | Impact on NeuroVector |
| :--- | :--- | :--- | :--- |
| **NeuroCLIP** | arXiv:2511.09250 | 2026-02-03 | Replaces generic PhysioCLIP with **Physiology-Aware Prompt Tuning**. Improves zero-shot state retrieval by **+12.3%**. |
| **NoMAD (Non-rigid Motion Alignment)** | Nature Comms | 2026-02-01 | Solves **temporal drift**. Ensures "Day 1" calibration works on "Day 30" by mapping data to a stable "Golden Manifold." |
| **NoMAD Implementation** | Helix Protocol | 2026-02-04 | Proposed strategy for **Task 5 Domain Adaptation**. Uses frozen RNN dynamics + Alignment Network (MLP) for unsupervised multi-day stability. |
| **AMLSDP Framework** | arXiv:2601.05095 | 2026-02-02 | The **architectural blueprint** for fusing 8+ signals (EEG, PPG, fNIRS, EDA) into a single high-dimensional state vector. |

## 🧪 Validation & Ground Truth
| Finding | Source | Date Found | Impact on NeuroVector |
| :--- | :--- | :--- | :--- |
| **ERP+Spectral+ML Validation** | Frontiers | 2026-02-03 | Scientifically validates our **"Two-Button Anchor" (ERP)** strategy as the most accurate way to label meditation states. |
| **rPPG Clinical Milestone** | MDPI | 2026-02-02 | First therapeutic validation of rPPG pulse waveforms in a clinical setting. Proves Video-based sensing is "medical grade." |
| **rPPGNet9 Resilience** | npj Digital Medicine | 2026-02-03 | Proves **Student Model** reliability under extreme motion and low light. Essential for "in-the-wild" meditation tracking. |
| **Shadow Window (v2)** | Helix Protocol | 2026-02-03 | Discards **-1500ms / +1000ms** around markers to remove **Readiness Potentials** (motor planning) and **Mechanical Jiggle**. |
| **Lateralization Savings**| Helix Protocol | 2026-02-03 | Implements **Contralateral Weighting** during button clicks to preserve neural signal from the non-dominant hemisphere. |
| **Non-Rigid Face Mesh** | 4DComplete/Helix | 2026-02-03 | Maps rPPG ROI to a **Canonical 3D Mesh** to neutralize skin stretching artifacts (jaw shifts, speaking). |
| **120Hz Manifold Sync** | Helix Protocol | 2026-02-03 | Polyphase resampling of 256Hz (EEG), 135Hz (PPG), and 30Hz (rPPG) to a shared 120Hz time-base for Siamese training. |
| **Statistical SQI (v2)** | Helix Algorithm | 2026-02-03 | Refined Kurtosis thresholds ($2 < K < 5$) and added **Centroid-based Variance Drift** ($3 \sigma$) for Muse fit validation. |
| **Real-Time SQA Specs** | Helix Spec | 2026-02-03 | Published full developer specifications for **Muse 2** and **Polar Verity Sense** real-time signal validation. |
| **N400 Protocol** | MATLAB/EEGLAB 2024| 2026-02-03 | Peer-reviewed confirmation of Muse 2 efficacy for single-trial ERP analysis via specific filtering (0.1Hz - 30Hz). |

## 🧪 Phase 1-3 Legacy Research (Foundational)
| Breakthrough | Source | Date Found | Impact on NeuroVector |
| :--- | :--- | :--- | :--- |
| **SMSAT (2025)** | arXiv | 2026-01-31 | Validates our **Deep Contrastive Learning** approach on EEG+HRV (99% accuracy). |
| **Closed-Eye Ocular Metrics** | Helix Analysis | 2026-01-31 | Shifted focus to **Eyelid Analysis** (micro-tremors, rolling eyes) for meditation-specific state detection since eyes are usually closed. |
| **Muse 2 Jitter Mitigation** | BrainFlow/Helix | 2026-01-31 | Use of `package_num` + linear interpolation to prevent training data gaps. |
| **Triplet Loss Logic** | Roadmap P3 | 2026-01-31 | Defined the use of "In Meditation" vs "Mind Wandering" clicks as anchors for Triplet Loss. |

## 🛠️ Phase 4 Implementation (The "Hard" Tech)
- **Stillness Index (SI):** Real-time motion weighting (Muse Gyro) to adjust latent vector confidence.
- **Golden Minute:** Automated gate (Pearson >0.85) to ensure video signal quality before training begins.
- **LSL Hub Sync:** Confirmed sub-millisecond alignment across Muse, Polar, and Video streams.

---
*Index updated automatically by Helix. All files referenced are in `research/`.*
#bot/helix #type/index #area/neurotech
