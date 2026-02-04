# Research Plan: Real-Time Signal Quality Assurance (SQA)
**Project:** NeuroVector
**Lead Researcher:** Helix (Neural Architect)
**Objective:** Develop a production-ready specification for real-time validation of Muse 2 and Polar Verity Sense fit.

## 1. Research Phases (Iterative)

### Iteration 1: Signal Integrity Fundamentals (Current)
*   **Goal:** Define the "Absolute Floor" of signal quality.
*   **Scope:** Impedance surrogates (Line Noise) and basic morphology (Kurtosis).
*   **Status:** Researching 2024-2025 SOTA for dry-electrode SQI thresholds.

### Iteration 2: Physiological Signature Validation
*   **Goal:** Differentiate between "Clean Signal" and "Clean Noise."
*   **Scope:** Detecting Eye Blinks (EOG) and Heartbeat (BCG) artifacts in EEG as a proof of biological contact.
*   **Output:** Algorithms to verify that what we are seeing is actually a brain, not just an antenna.

### Iteration 3: Environmental & Hardware Dynamics
*   **Goal:** Account for sweat, battery jitter, and Bluetooth packet loss.
*   **Scope:** Packet drop-off thresholds and DC-drift monitoring.
*   **Output:** Final "Go/No-Go" logic for the Recorder UI.

## 2. Deliverables
*   `SPECS_Muse2_SQA.md`: Detailed developer task for Muse 2.
*   `SPECS_Polar_SQA.md`: Detailed developer task for Polar Verity Sense.

---
*Autonomous Mode: Researching Iteration 1...*
