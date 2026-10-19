# Model card — NeuroSignal AI v0.1

## Intended use
Education and portfolio demonstration: recover a dominant injected frequency-band label from synthetic sinusoid mixtures. Users can study how spectral features and noise affect classification.

## Not intended for
Diagnosis, treatment, seizure detection, sleep staging, emotion/attention recognition, clinical decisions, or conclusions about an individual. Do not interpret the four labels as brain or mental states. Real EEG upload and model inference on human recordings are deliberately absent.

## Training and evaluation
400 independently generated waveforms; balanced four-class labels. Four normalized bandpower features. Random Forest with 150 trees, maximum depth six, minimum two observations per leaf, random seed 42. Training generator seed 2026; test seed 2027; high-noise stress seed 2028. The test and stress sets each contain 160 waveforms. No personal or biological data is used.

## Evidence
See `reports/evaluation.json` for measured scores. The simple bandpower rule is reported alongside the learned model. A high synthetic score can reflect generator simplicity. No real EEG accuracy, subgroup performance, calibration, external validation or clinical efficacy has been measured.

## Limitations
The generator lacks realistic multichannel correlations, electrode artifacts, anatomical information and subject variability. It uses hand-designed signals and frequency ranges. High-noise observations can differ from the intended generator label. Relative bandpower hides absolute amplitude; band width affects integrated noise power. The UI does not present classifier votes as clinical confidence.

## Reproducibility and privacy
Each app instance trains from fixed seeds. Interactive examples use a separate user-controlled seed. Processing uses local memory with no external AI calls or application-level persistence. CSV and JSON exports contain synthetic signals or summary values only. Dependency versions and numerical platforms can affect exact results.
