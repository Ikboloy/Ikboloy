# ChromaCount | Visual question answering on touching objects

Can a visual counter distinguish two touching disks of the same color? This small diagnostic compares an inspectable computer-vision baseline with an optional local vision-language model. Each image receives three questions: how many red, blue and green disks are visible? The generator records the number of disks **drawn**, independently of pixel segmentation.

## Try it

From this directory, using Python 3.10+:

    python -m pip install -r requirements.txt
    python bench.py

Open a PNG in run/ and compare your own answer with the corresponding row in run/report.json. Every row includes the image filename, question color, ground truth and prediction. New experiments can use a different seed and output directory:

    python bench.py --scenes 20 --seed 732 --output second-run

## Optional multimodal LLM

Start Ollama locally and install a vision-capable model supported by your machine. Substitute its installed tag for MODEL_TAG:

    python bench.py --scenes 2 --model MODEL_TAG --output vlm-trial

The runner sends the PNG and question to localhost, never the answer key. It saves the raw reply; responses that are not a single nonnegative integer of up to three digits count as incorrect. A connection error stops the run rather than silently substituting the baseline. [Ollama vision API](https://docs.ollama.com/capabilities/vision).

## Measured baseline (seed 2026; 12 paired scenes)

| Condition | Exact answers |
| --- | --- |
| Separate disks | 36 / 36 |
| Same scene plus one overlapping disk | 24 / 36 |

The baseline counts regions of exactly matching color using four-neighbor connectivity. In each overlapping pair it merges two disks into one; only the question about that color changes. The deliberately constructed difference explains the score. These are synthetic diagnostic cases, not evidence of real-world detection accuracy. Three questions on one image are related observations. No live VLM was run for the published numbers; the model field in the bundled report is null.

[Per-question results](baseline-report.json). Re-run the default command to regenerate the named images. For a portfolio extension, record an actual model tag, model version, raw responses and per-color error examples on the same images.
