# Hi, I'm Sobirova Ikboloy

Computer Engineering graduate of **Keimyung University**, based in South Korea. I build practical AI applications with reproducible tests, visible evidence and documented limitations.

[Portfolio](https://ikboloy.github.io/) · [Project details](https://ikboloy.github.io/projects/) · [Email](mailto:sobirovaiqbola4@gmail.com)

## Featured applications

| Project | What it demonstrates | Evidence |
| --- | --- | --- |
| [ChromaCount](projects/chromacount) | Image question answering: CV baseline and optional local VLM | 72 synthetic questions; per-question results |
| [Document Assistant](https://github.com/Ikboloy/document-assistant) | PDF retrieval, source-page exports and optional cited AI answers | 13 tests; reproducible EN/KR retrieval benchmark |
| [ModelScope](https://github.com/Ikboloy/ai-model-monitoring) | Prediction API, latency/error monitoring, PSI drift and CSV/JSON reports | 11 backend tests; frontend build; held-out Iris result 40/45 |
| [NeuroSignal AI](projects/neurosignal-ai) | Interactive synthetic signal analysis and baseline comparison | 9 tests; 76.88% RF accuracy on a high-noise synthetic stress set |
| [Rhythm AI](projects/rhythm-ai) | Browser-local work sessions and fixed/adaptive break reminders | 6 tests; research protocol; no human-study outcomes yet |

### Document Assistant
Find passages in a PDF and inspect the original source pages. Search runs without an API key; optional generation requires your own key. Lexical retrieval can return irrelevant passages, so the benchmark reports false matches openly.

[Setup, screenshots and results](https://github.com/Ikboloy/document-assistant)

### ModelScope
Serve a real Iris classifier and inspect its recorded prediction attempts. Demo traffic is labeled; missing ground-truth labels mean live accuracy is not measured.

[Setup, screenshots and monitoring definitions](https://github.com/Ikboloy/ai-model-monitoring)

### NeuroSignal AI
Generate synthetic rhythms, inspect spectra and compare a Random Forest with a bandpower baseline. The easy synthetic test scores 100%, but high-noise performance drops. **No human EEG, emotion or clinical inference is validated.**

[Setup](projects/neurosignal-ai) · [Evaluation report](projects/neurosignal-ai/reports/evaluation.json) · [Model card](projects/neurosignal-ai/MODEL_CARD.md)

### Rhythm AI
![Rhythm AI browser interface](projects/rhythm-ai/docs/screenshots/app.jpg)

A working browser prototype for a future study of break-reminder timing. Self-reported energy and session history drive a transparent rule; this is **not a trained emotion-prediction model**.

[Run locally](projects/rhythm-ai#run) · [Protocol](projects/rhythm-ai/PROTOCOL.md)

## Engineering focus
Python · JavaScript/React · FastAPI · Streamlit · scikit-learn · SQLite · GitHub Actions

I currently work as a Developer at **주식회사 한국키네티코엔지니어링**. These are personal portfolio projects, not my employer's products.

## Learning archive
Coursework remains available separately: [Iris TFLite](https://github.com/Ikboloy/iris-tflite-classifier), [Student Admission Analysis](https://github.com/Ikboloy/Student-Admission-Analysis), and [Git practice](https://github.com/Ikboloy/GitPractice).
