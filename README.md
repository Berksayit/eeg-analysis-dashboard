# 🧠 EEG Analysis Dashboard (Streamlit)

An interactive EEG analysis tool built with Streamlit and MNE-Python.

This application allows users to upload EEG recordings and perform advanced signal analysis with intuitive visualizations and automated reporting.

---

## 🚀 Features

- Upload .fif or .edf EEG files
- Automatic preprocessing (1–40 Hz bandpass + notch filter)
- Power Spectral Density (PSD) computation (Welch method)
- Band power extraction per channel:
  - Delta
  - Theta
  - Alpha
  - Beta
  - Gamma
- Raw vs filtered signal visualization
- Topographic maps (BioSemi64 montage)
- Channel-based band power bar charts
- Side-by-side comparison of two EEG datasets
- Automated PDF report generation

---

## 📊 Visualizations

- Raw EEG signal
- Filtered EEG signal
- Power spectrum (PSD)
- Band power distribution
- Topographic brain maps

---

## 📦 Installation

```bash
git clone https://github.com/your-username/eeg-dashboard.git
cd eeg-dashboard
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt