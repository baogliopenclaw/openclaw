# Developer Task: Real-Time Signal Quality Assurance (SQA) for Polar Verity Sense
**Project:** NeuroVector
**Implementation Tier:** Research-Grade Real-Time Validation

## 🎯 Objective
Implement a multi-stage real-time validator for the Polar Verity Sense PPG stream to ensure all heart-rate and pulse-waveform data is medically valid and motion-stable.

---

## 🛠️ Multi-Stage Validation Logic

### Stage 1: Morphology Validation (The "Asymmetry" Test)
Monitor the statistical shape of the PPG waveform.
1.  **Skewness SQI ($S_{SQI}$):** 
    *   **Scientific Basis:** Clean PPG peaks are asymmetrical. If skewness is near 0, the sensor is likely capturing ambient light leak or flat-line noise.
    *   **FAIL:** If skewness drops below $0.1$ or rises above $0.8$ in a 5s sliding window.
    *   **UI Alert:** "Inconsistent PPG - Tighten Band."
2.  **Kurtosis SQI ($K_{SQI}$):**
    *   **FAIL:** If $K > 5.0$ (High motion artifacts/Sudden shifts).
    *   **UI Alert:** "Arm Motion Detected."

### Stage 2: "Heartbeat Ghost" Prevention (Spectral Consistency)
Ensure the pulse frequency is biologically plausible.
1.  **Zero-Crossing Rate (ZCR) Jitter:**
    *   **Criteria:** Calculate the ZCR of the derivative of the PPG signal.
    *   **FAIL:** If the variance of the ZCR over 10s is $>20\%$, the sensor is sliding.
    *   **UI Alert:** "Signal Sliding - Reposition Sensor."

### Stage 3: SDK Stream Health
1.  **Packet Batch Integrity:**
    *   **FAIL:** If the 25-second "Cold Start" window passes without a full PPG batch.
    *   **UI Alert:** "Initializing sensor..." (Wait 25s).
2.  **IMU Jitter Check:**
    *   **Criteria:** Monitor the ACC-X/Y/Z variance.
    *   **FAIL:** If total ACC variance $> 0.5G$ for more than 2s.
    *   **UI Alert:** "Stationary calibration failed."

---

## 🏗️ Implementation Guidelines
*   **Buffer:** 5-second sliding window (required for stable skewness calculation).
*   **Sample Rate:** 135 Hz (PMD Standard).
*   **Placement Logic:** Focus metrics on the **Medial Bicep** placement.

---
**Reference:** Helix Signal Integrity Protocol v1.2 (NeuroVector Research).
#bot/helix #type/spec #area/dev
