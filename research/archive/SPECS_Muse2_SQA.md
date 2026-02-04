# Developer Task: Real-Time Signal Quality Assurance (SQA) for Muse 2
**Project:** NeuroVector
**Implementation Tier:** Research-Grade Real-Time Validation

## 🎯 Objective
Implement a multi-stage real-time validator for the Muse 2 EEG stream to ensure all recorded data is biologically valid and free from disqualifying artifacts.

---

## 🛠️ Multi-Stage Validation Logic

### Stage 1: The "Absolute Floor" (Hardware Connectivity)
Monitor the hardware integrity of the 4 electrodes (AF7, AF8, TP9, TP10).
1.  **Line-Noise Ratio (LNR):** Calculate the Power Spectral Density (PSD) using a 1s sliding window.
    *   **FAIL:** If power at 50/60Hz is $>35\%$ of total signal power (1-40Hz).
    *   **UI Alert:** "High Interference - Check Fit."
2.  **Kurtosis Centroid:** Monitor the distribution of the raw signal.
    *   **FAIL:** If $K > 5.0$ (Burst noise/Spikes) or $K < 2.0$ (Flat signal/Dropout).
    *   **UI Alert:** "Noisy Signal - Stay Still."

### Stage 2: "Biological Verified" (Proof of Contact)
Verify that the device is actually touching a human brain, not a static object.
1.  **RT-Blink Detection:** Monitor frontal channels (AF7/AF8) during the 10s calibration.
    *   **Criteria:** Signal amplitude $>150\mu V$ with a duration of $200ms - 400ms$.
    *   **PASS:** At least 2 blinks detected in the first 10s.
    *   **UI Alert:** "Blink to verify contact..."

### Stage 3: Environmental Robustness
1.  **DC Drift Monitoring (Sweat Artifacts):**
    *   **FAIL:** If the 1s mean of the raw signal drifts by more than $500\mu V$ from the session baseline.
    *   **UI Alert:** "Signal Wandering - Wipe Forehead."
2.  **Packet Loss Check (Bluetooth Jitter):**
    *   **FAIL:** If the LSL stream reports $>5\%$ dropped samples over a 5s window.
    *   **UI Alert:** "Connection Weak - Bring device closer."

---

## 🏗️ Implementation Guidelines
*   **Buffer:** Use a 1-second (256 samples) sliding window for real-time calculations.
*   **Thresholds:** Must be configurable via a `settings.json` file.
*   **UI Integration:** Provide a "Quality Score" (0-100%) and a "Biological Verified" checkmark.

---
**Reference:** Helix Signal Integrity Protocol v1.2 (NeuroVector Research).
#bot/helix #type/spec #area/dev
