# Research Plan: High-Fidelity Signal Integrity Protocol (SI-Protocol v1.0)
**Project:** NeuroVector (Latent Space Alignment)
**Lead Researcher:** Helix (Neural Architect)
**Stakeholder:** Michael

## 1. Research Objectives
Develop a mathematically rigorous protocol for detecting signal quality and neutralizing motor-intent artifacts during multi-modal dataset acquisition (EEG + PPG + rPPG).

## 2. Methodology & Phases

### Phase 1: Statistical Signal Quality Index (SQI) Refinement
*   **Goal:** Move beyond simple variance to multi-domain signal validation.
*   **Focus Areas:** 
    *   EEG Line-Noise Ratio (LNR) and Kurtosis-based artifact detection.
    *   PPG Skewness and Zero-Crossing Rate (ZCR) for contact validation.
*   **Output:** Precise threshold definitions for "Research-Grade" vs. "Discard" sessions.

### Phase 2: Neuro-Mechanical Artifact Neutralization
*   **Goal:** Isolate pure meditation states from "Motor Planning" and "Mechanical Jiggle."
*   **Focus Areas:**
    *   Readiness Potential (Bereitschaftspotential) timing analysis.
    *   Headset mechanical oscillation decay rates post-physical-click.
*   **Output:** The "Shadow Window" excision protocol.

### Phase 3: Cross-Modal Sampling Synchronization
*   **Goal:** Harmonize EEG (256Hz), PPG (135Hz), and rPPG (30fps).
*   **Focus Areas:**
    *   Sub-millisecond LSL Hub alignment validation.
    *   Handling non-uniform sampling in rPPG extraction.
*   **Output:** Temporal alignment matrix for Siamese training.

## 3. Iteration Log
*   **Iteration 1 (Current):** Basic SQI thresholds and initial Shadow Window definition (-1.5s / +1.0s).
*   **Iteration 2 (Current):** Deep research into "Readiness Potential" lateralization and Non-Rigid Face Mesh alignment.
*   **Iteration 3 (Final):** Finalized cross-modal sampling rate harmonization (120Hz Manifold) using polyphase resampling and cross-correlation phase alignment.
*   **Iteration 4 (Final):** Generated Developer Specifications for Muse 2 and Polar SQA implementation.

---
*Status: COMPLETE - ALL DELIVERABLES PUBLISHED*
