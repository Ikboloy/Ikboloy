# Ikboloy Sobirova · Computer Vision & Applied AI

I build stereo vision systems and software for evaluating ML models. I work across Python, C++ and CUDA, and build APIs and dashboards with FastAPI and React.

Computer Engineering graduate, **Keimyung University** · South Korea  
Developer experience at **주식회사 한국키네티코엔지니어링** · The projects below are independent work.

[Portfolio](https://ikboloy.github.io/) · [Email](mailto:sobirovaiqbola4@gmail.com) · [ORCID](https://orcid.org/0009-0009-8032-9837)

## [NeuroSense AI](https://github.com/Ikboloy/NeuroSense-AINeuroSense-AI) · When should a depth estimate be trusted?

I built a stereo matcher and trained a small neural network to decide when a correction helps. In the interactive demo, raise the confidence threshold to see which parts of a scene lose depth estimates.

**[Try the stereo demo](https://huggingface.co/spaces/Ikbola/NeuroSense-Stereo-Lab)** · [Inspect the CUDA code](https://github.com/Ikboloy/NeuroSense-AINeuroSense-AI/blob/main/experiments/texture-diagnostic/stereo_gpu.cu) · [Reproduce in Colab](https://colab.research.google.com/github/Ikboloy/NeuroSense-AINeuroSense-AI/blob/main/experiments/texture-diagnostic/precision.ipynb)

On an NVIDIA T4, FP32 processed **231 stereo pairs/s** versus 116 for FP64. Both produced 452 errors over two pixels across 344,749 retained estimates on four image pairs. [Benchmark scope and limitations](https://github.com/Ikboloy/NeuroSense-AINeuroSense-AI#engineering-results) · [Research preprint](https://doi.org/10.5281/zenodo.24299509)

## Selected projects

| Project | Engineering decision | Explore |
| --- | --- | --- |
| [Chessboard Vision](https://github.com/Ikboloy/chessboard-vision) | I kept a 10,328-parameter CNN for CPU inference. It classified 101/107 labeled crops correctly at 0.19 ms per crop, versus 104/107 at 9.42 ms for ResNet18. | [Error analysis](https://ikboloy.github.io/chess/) |
| [Document Assistant](https://github.com/Ikboloy/document-assistant) | I tested whether PDF search returns evidence when the answer is missing. It ranked the right page first on six answerable examples but returned irrelevant passages for both unanswered cases. | [Retrieval evaluation](https://github.com/Ikboloy/document-assistant#offline-retrieval-evaluation) |
| [ModelScope](https://github.com/Ikboloy/ai-model-monitoring) | I instrumented a FastAPI prediction service to track latency, errors and input drift. The dashboard separates held-out accuracy from unlabeled live traffic. | [Run with Docker](https://github.com/Ikboloy/ai-model-monitoring#quick-start-with-docker) |
| [AeroSense AI](https://github.com/Ikboloy/colab/tree/main/AeroSense) | I compared gradient boosting, LSTMs and Transformers on aircraft reports. Longer history improved five-minute recall from 33.4% to 36.8% at 40 false positives in the June 2020 test. | [Dashboard](https://ikboloy.github.io/aero29.html) |

[More experiments, benchmarks and coursework](PROJECTS.md)
