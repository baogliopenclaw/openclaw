# 🧪 Research Log: NoMAD Integration for NeuroVector (Domain Adaptation)
**Date:** 2026-02-04
**Researcher:** Helix
**Status:** PROPOSED FOR TASK 5

## 📌 Breakthrough: Nonlinear Manifold Alignment with Dynamics (NoMAD)
**Source:** Karpowicz et al., *Nature Communications* (2025)
**Core Concept:** Uses a Recurrent Neural Network (RNN) based on the LFADS (Latent Factor Analysis via Dynamical Systems) architecture to model underlying neural dynamics. It performs unsupervised alignment by freezing the dynamics model (trained on "Day 0") and training a lightweight "Alignment Network" to map "Day K" data onto the original manifold using KL divergence loss between latent state distributions.

## 🎯 Relevancy to NeuroVector
NeuroVector currently faces "Temporal Drift" where the relationship between physiological signals (EEG, PPG) and the meditation state manifold shifts due to sensor placement, skin impedance, or baseline physiological changes over weeks.

### Key Advantages for Task 5 (Domain Adaptation):
1. **Unsupervised Alignment:** NoMAD allows for recalibration *without* the user having to do a new "Two-Button Anchor" session every day. It can align based on passive data collected during meditation.
2. **Dynamics-Aware:** Unlike simple linear alignment (CCA) or distribution alignment (ADAN), NoMAD understands the *evolution* of the signal over time (e.g., the specific "slope" of a relaxing heart rate or the "rhythm" of Alpha-Theta transitions).
3. **Low Latency (Causal Inference):** The 2025 paper demonstrates a sliding-window causal approach suitable for real-time BCI. This fits our **120Hz Manifold** requirements.

## 🛠️ Proposed Implementation Strategy
1. **The "Day 0" Anchor:** The first high-quality meditation session (with manual button markers) serves as the "Golden Dynamics" reference.
2. **The Alignment Network:** Implement a 2-layer MLP as the `AlignmentNetwork` that transforms incoming 120Hz resampled signal vectors before they enter the main NeuroVector encoder.
3. **KL Divergence Loss:** During the first 5 minutes of any new session, run a background training loop that minimizes the KL divergence between current latent factors and the "Golden Dynamics" factors.
4. **Frozen Generator:** Keep the main latent-to-state decoder frozen to ensure the "Meditation Index" value ($0.0 - 1.0$) remains semantically consistent over months.

## 📈 Expected Impact
- **Stability:** Reduction in "Calibration Decay."
- **Accuracy:** Zero-shot state retrieval improvement (estimated +10-15% based on paper results).
- **UX:** Eliminates the need for repetitive supervised calibration.

---
*Helix: "Why re-calibrate when you can just align the universe? Or at least the latent space."*
