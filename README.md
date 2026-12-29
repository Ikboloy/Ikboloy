# Sobirova Ikboloy · Computer Vision & Applied AI

Computer Engineering graduate of **Keimyung University**, based in South Korea. My independent research focuses on **Computer Vision, stereo depth estimation and confidence-aware 3D perception**, with a long-term interest in assistive AI. I also build LLM applications and ML monitoring tools.

[Portfolio](https://ikboloy.github.io/) · [Project details](https://ikboloy.github.io/projects/) · [Email](mailto:sobirovaiqbola4@gmail.com)

## Latest research · [AeroSense AI](https://github.com/Ikboloy/colab/tree/main/AeroSense)

**Can flight history predict the next turbulence report?** I compared gradient boosting, LSTMs and Transformers on NOAA aircraft observations. In a June 2020 test, expanding the gradient boosting model’s history from 5 to 15 minutes raised five-minute recall from **33.4% to 36.8%** with the same 40 false positives. The harder problem remains: no model in the June comparison detected a positive report after 30 minutes without one.

[Interactive dashboard](https://ikboloy.github.io/aero29.html) · [Hugging Face Space](https://huggingface.co/spaces/Ikbola/AeroSense-29) · [Working paper](https://github.com/Ikboloy/colab/blob/main/AeroSense/working-paper-29.md)

[Run the June experiment in Colab](https://colab.research.google.com/github/Ikboloy/colab/blob/main/AeroSense/AeroSense_29.ipynb) · [Explore all 29 experiments](https://github.com/Ikboloy/colab/tree/main/AeroSense) · [See where the models fail](https://github.com/Ikboloy/colab/blob/main/AeroSense/AeroSense_27.ipynb)

## Featured experiment · [Chessboard Vision](https://github.com/Ikboloy/chessboard-vision)

How much accuracy does a larger model buy on a CPU? On **107 pieces from 8 photos**, ResNet18 recognized 104, MobileNetV3-Small 102, and my 10,328-parameter CNN 101. I kept the small CNN for the local app: its median inference time was 0.19 ms per crop versus 9.42 ms for ResNet18 on the test CPU. This measures labeled crops, not whole boards.

[Explore errors by piece](https://ikboloy.github.io/chess/) · [Reproduce the comparison](https://github.com/Ikboloy/chessboard-vision#transfer-learning-comparison) · [Inspect code locally](https://ikboloy.github.io/codeorigin/) · [Try the Rhythm timer](https://ikboloy.github.io/rhythm/)

## Research focus — NeuroSense AI

### [NeuroSense AI: confidence-aware stereo depth](https://github.com/Ikboloy/NeuroSense-AINeuroSense-AI)

How can stereo depth estimates expose their errors and unknown regions before they are used in assistive perception?

- **Current software:** disparity-to-depth conversion, signed left–right consistency checks, disparity error metrics and near-surface analysis.
- **Reproducibility:** a packaged Chess1 evaluation command, archived metrics and an opt-in dataset regression test. Middlebury data must be obtained separately.
- **Research stage:** early offline research software. Assistive navigation and haptic feedback are future goals; no user study or pedestrian safety validation is claimed.

[Source and installation](https://github.com/Ikboloy/NeuroSense-AINeuroSense-AI) · [Chess1 reproduction guide](https://github.com/Ikboloy/NeuroSense-AINeuroSense-AI/blob/main/docs/CHESS1_PACKAGE_REPRODUCTION.md) · [Research preprint on Zenodo](https://doi.org/10.5281/zenodo.24299509)

The Zenodo record is a **preprint**, not a peer-reviewed journal publication. This is my independent personal research.

## Supporting AI applications

| Project | What it demonstrates | Evidence |
| --- | --- | --- |
| [ChromaCount](https://github.com/Ikboloy/Ikboloy/tree/main/projects/chromacount) | Image question answering: CV baseline and optional local VLM | 72 synthetic questions; per-question results |
| [Document Assistant](https://github.com/Ikboloy/document-assistant) | PDF retrieval, source-page exports and optional cited AI answers | 13 tests; reproducible EN/KR retrieval benchmark |
| [ModelScope](https://github.com/Ikboloy/ai-model-monitoring) | Prediction API, latency/error monitoring, PSI drift and CSV/JSON reports | 11 backend tests; frontend build; held-out Iris result 40/45 |
| [NeuroSignal AI](https://github.com/Ikboloy/Ikboloy/tree/main/projects/neurosignal-ai) | Interactive synthetic signal analysis and baseline comparison | 9 tests; 76.88% RF accuracy on a high-noise synthetic stress set |
| [Rhythm AI](https://github.com/Ikboloy/Ikboloy/tree/main/projects/rhythm-ai) | Browser-local work sessions and fixed/adaptive break reminders | 6 tests; research protocol; no human-study outcomes yet |

### Document Assistant
Find passages in a PDF and inspect the original source pages. Search runs without an API key; optional generation requires your own key. Lexical retrieval can return irrelevant passages, so the benchmark reports false matches openly.

[Setup, screenshots and results](https://github.com/Ikboloy/document-assistant)

### ModelScope
Serve a real Iris classifier and inspect its recorded prediction attempts. Demo traffic is labeled; missing ground-truth labels mean live accuracy is not measured.

[Setup, screenshots and monitoring definitions](https://github.com/Ikboloy/ai-model-monitoring)

### NeuroSignal AI
Generate synthetic rhythms, inspect spectra and compare a Random Forest with a bandpower baseline. The easy synthetic test scores 100%, but high-noise performance drops. **No human EEG, emotion or clinical inference is validated.**

[Setup](https://github.com/Ikboloy/Ikboloy/tree/main/projects/neurosignal-ai) · [Evaluation report](https://github.com/Ikboloy/Ikboloy/blob/main/projects/neurosignal-ai/reports/evaluation.json) · [Model card](https://github.com/Ikboloy/Ikboloy/blob/main/projects/neurosignal-ai/MODEL_CARD.md)

### Rhythm AI
![Rhythm AI browser interface](https://raw.githubusercontent.com/Ikboloy/Ikboloy/main/projects/rhythm-ai/docs/screenshots/app.jpg)

A working browser prototype for a future study of break-reminder timing. Self-reported energy and session history drive a transparent rule; this is **not a trained emotion-prediction model**.

[Run locally](https://github.com/Ikboloy/Ikboloy/tree/main/projects/rhythm-ai#run) · [Protocol](https://github.com/Ikboloy/Ikboloy/tree/main/projects/rhythm-ai/PROTOCOL.md)

## Research and engineering focus

- **Computer Vision:** stereo matching, depth estimation, consistency checks and offline 3D evaluation.
- **LLM applications:** document retrieval, source-page evidence and explicit evaluation limits.
- **ML engineering:** prediction APIs, monitoring, reproducible experiments and automated tests.

Python · PyTorch · OpenCV · JavaScript/React · FastAPI · Streamlit · scikit-learn · SQLite · GitHub Actions

## Next research milestones

- Make installation and dataset-backed evaluation reproducible from a clean environment.
- Compare depth error and retained-pixel coverage across several stereo scenes.
- Document failure cases, parameters and runtime alongside results.
- Explore haptic interaction only after the offline perception evaluation is established.

These are planned milestones, not completed results.

I currently work as a Developer at **주식회사 한국키네티코엔지니어링**. These are personal portfolio projects, not my employer's products.

## Learning archive
Coursework remains available separately: [Iris TFLite](https://github.com/Ikboloy/iris-tflite-classifier), [Student Admission Analysis](https://github.com/Ikboloy/Student-Admission-Analysis), and [Git practice](https://github.com/Ikboloy/GitPractice).
