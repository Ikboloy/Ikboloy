"""Run: streamlit run app.py"""
import json
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from core import BANDS, LABELS, FS, features, simulate, spectrum, train_and_evaluate

st.set_page_config(page_title="NeuroSignal AI", page_icon="🧠", layout="wide")
st.markdown("### NEUROSCIENCE × MACHINE LEARNING")
st.title("NeuroSignal AI")
st.markdown("Explore how frequency patterns become machine-learning features.")
st.info("Synthetic signal laboratory • No human recordings • Not a diagnostic tool")


@st.cache_resource
def trained():
    return train_and_evaluate()


with st.sidebar:
    st.header("Signal studio")
    label = st.selectbox("Simulated dominant rhythm", LABELS, index=2)
    noise = st.slider("Noise strength", 0.0, 4.0, 0.6, 0.1)
    seed = st.number_input("Signal seed", 0, 1000000, 91, 1)
    seconds = st.slider("Duration (seconds)", 4, 20, 8)
    st.caption("128 Hz • One synthetic channel • Arbitrary amplitude units")
    st.markdown("**Sobirova Ikboloy**  \nComputer Engineering · Keimyung University")

model, report = trained()
t, x = simulate(label, int(seed), noise, seconds)
feat = features(x)
pred = model.predict(feat.reshape(1, -1))[0]
f, p = spectrum(x)
a, b, c = st.columns(3)
a.metric("Model prediction", pred)
b.metric("Generator label", label)
c.metric("Strongest band", LABELS[int(np.argmax(feat))])
st.caption("Predictions describe this synthetic waveform, not attention, sleep, emotion or health.")
studio, evaluation, about = st.tabs(["Signal & spectrum", "Model evaluation", "How it works"])
with studio:
    fig = go.Figure(go.Scatter(x=t, y=x, line=dict(color="#28c7b7", width=1.3)))
    fig.update_layout(title="Synthetic signal", xaxis_title="Time (s)", yaxis_title="Amplitude (a.u.)", height=300)
    st.plotly_chart(fig, use_container_width=True)
    left, right = st.columns(2)
    with left:
        mask = (f >= 1) & (f < 30)
        psd = go.Figure(go.Scatter(x=f[mask], y=p[mask], fill="tozeroy", line_color="#8b7ff5"))
        psd.update_layout(title="Welch power spectrum", xaxis_title="Frequency (Hz)", yaxis_title="PSD (a.u.²/Hz)", height=320)
        st.plotly_chart(psd, use_container_width=True)
    with right:
        bar = go.Figure(go.Bar(x=LABELS, y=feat*100, marker_color=["#6a8caf", "#8b7ff5", "#28c7b7", "#f2b36d"]))
        bar.update_layout(title="Relative band power", yaxis_title="Share of 1–30 Hz power (%)", yaxis_range=[0, 100], height=320)
        st.plotly_chart(bar, use_container_width=True)
    st.download_button("Download synthetic signal CSV", pd.DataFrame({"time_s": t, "amplitude_au": x}).to_csv(index=False), "synthetic_signal.csv", "text/csv")
    result = {"synthetic": True, "sample_rate_hz": FS, "seed": int(seed), "noise": noise,
              "duration_s": seconds, "generator_label": label, "prediction": str(pred),
              "relative_band_power": dict(zip(LABELS, feat.tolist()))}
    st.download_button("Download analysis JSON", json.dumps(result, indent=2), "analysis.json", "application/json")
with evaluation:
    st.subheader("Held-out synthetic signals")
    st.write("400 independent training signals; 160 test signals; 160 high-noise stress signals. Fixed model settings; independent random seeds.")
    rows = []
    for key, name in [("test", "Held-out test"), ("high_noise_stress", "High-noise stress")]:
        r = report[key]
        rows.append({"Dataset": name, "Accuracy": r["accuracy"], "Macro F1": r["macro_f1"], "Bandpower rule accuracy": r["bandpower_baseline_accuracy"]})
    st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
    st.caption("The transparent baseline selects the band with the greatest power. AI is not assumed to outperform it.")
    cm = go.Figure(go.Heatmap(z=report["test"]["confusion_matrix"], x=LABELS, y=LABELS, texttemplate="%{z}", colorscale="Teal"))
    cm.update_layout(title="Held-out confusion matrix", xaxis_title="Predicted", yaxis_title="Generator label", height=360)
    st.plotly_chart(cm, use_container_width=True)
    st.warning("These scores measure recovery of synthetic generator labels only. No real EEG performance has been measured.")
    st.download_button("Download evaluation report", json.dumps(report, indent=2), "evaluation.json", "application/json")
with about:
    st.markdown("""
**Pipeline:** sinusoid mixtures + noise → Welch spectrum → four relative band powers → Random Forest.

This project uses these explicit analysis conventions: Delta 1–4, Theta 4–8,
Alpha 8–13 and Beta 13–30 Hz, with lower-inclusive, upper-exclusive boundaries.
Band definitions vary across research protocols. These are waveform labels, not mental states.

**Why synthetic first?** The pipeline can be reproduced without personal data or paid APIs.
Real EEG has artifacts, spatial structure and biological variation this generator does not model.

**Next research step:** use a licensed public EEG dataset, define a scientific target,
perform artifact handling, and separate participants between training and evaluation.

[Source and setup](https://github.com/Ikboloy/Ikboloy/tree/main/projects/neurosignal-ai)
""")
