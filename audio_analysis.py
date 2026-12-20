
import streamlit as st
import librosa
import librosa.display
import matplotlib.pyplot as plt
import tempfile
import os
import numpy as np
from transformers import pipeline


MODEL_NAME = "MelodyMachine/Deepfake-audio-detection-V2"


@st.cache_resource
def load_audio_model():
    return pipeline(
        "audio-classification",
        model=MODEL_NAME,
        device=-1
    )


def detect_audio(audio, sample_rate):

    model = load_audio_model()

    # Convert audio to 16 kHz
    audio_16k = librosa.resample(
        audio,
        orig_sr=sample_rate,
        target_sr=16000
    )

    # Analyze up to 60 seconds
    audio_16k = audio_16k[:60 * 16000]

    segment_size = 5 * 16000

    fake_scores = []
    real_scores = []

    for start in range(0, len(audio_16k), segment_size):

        segment = audio_16k[start:start + segment_size]

        if len(segment) < 16000:
            segment = np.pad(
                segment,
                (0, 16000 - len(segment))
            )

        results = model(
            {
                "raw": segment,
                "sampling_rate": 16000
            },
            top_k=2
        )

        scores = {
            item["label"].lower(): item["score"]
            for item in results
        }

        fake_scores.append(scores.get("fake", 0))
        real_scores.append(scores.get("real", 0))

    return {
        "fake": float(np.mean(fake_scores)),
        "real": float(np.mean(real_scores))
    }


def audio_analysis():

    st.title("🎧 Audio Forensics")

    st.write(
        "Analyze audio signals and screen for "
        "potentially AI-generated speech."
    )

    uploaded_file = st.file_uploader(
        "Upload an audio file",
        type=["wav", "mp3", "ogg", "flac"]
    )

    if uploaded_file:

        st.audio(uploaded_file)

        if st.button("🔍 Analyze Audio"):

            temp_path = None

            try:

                suffix = os.path.splitext(
                    uploaded_file.name
                )[1]

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=suffix
                ) as temp:

                    temp.write(uploaded_file.getvalue())
                    temp_path = temp.name

                with st.spinner(
                    "Loading AI model and analyzing audio..."
                ):

                    audio, sample_rate = librosa.load(
                        temp_path,
                        sr=22050,
                        mono=True
                    )

                    if len(audio) == 0:
                        st.error("The uploaded audio is empty.")
                        return

                    duration = librosa.get_duration(
                        y=audio,
                        sr=sample_rate
                    )

                    st.subheader("Audio Information")

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Duration",
                        f"{duration:.2f} seconds"
                    )

                    col2.metric(
                        "Sample Rate",
                        f"{sample_rate} Hz"
                    )

                    st.subheader("AI Audio Screening")

                    result = detect_audio(
                        audio,
                        sample_rate
                    )

                    fake_score = result["fake"]
                    real_score = result["real"]

                    if fake_score > real_score:

                        st.error(
                            "Model prediction: Potentially "
                            "AI-generated or spoofed speech"
                        )

                        confidence = fake_score

                    else:

                        st.success(
                            "Model prediction: More consistent "
                            "with real speech"
                        )

                        confidence = real_score

                    st.metric(
                        "Model confidence score",
                        f"{confidence * 100:.2f}%"
                    )

                    st.progress(confidence)

                    st.caption(
                        "This score represents the model's "
                        "prediction confidence, not guaranteed accuracy."
                    )

                    st.warning(
                        "Experimental AI screening only. "
                        "The model may make mistakes, especially "
                        "on unfamiliar voices, languages or recording "
                        "conditions. Do not treat this result as proof."
                    )

                    st.subheader("Waveform")

                    fig, ax = plt.subplots()

                    librosa.display.waveshow(
                        audio,
                        sr=sample_rate,
                        ax=ax
                    )

                    ax.set_xlabel("Time")
                    ax.set_ylabel("Amplitude")

                    st.pyplot(fig)
                    plt.close(fig)

                    st.subheader("Spectrogram")

                    spectrogram = librosa.amplitude_to_db(
                        np.abs(librosa.stft(audio)),
                        ref=np.max
                    )

                    fig, ax = plt.subplots()

                    librosa.display.specshow(
                        spectrogram,
                        sr=sample_rate,
                        x_axis="time",
                        y_axis="log",
                        ax=ax
                    )

                    ax.set_title("Audio Frequency Analysis")

                    st.pyplot(fig)
                    plt.close(fig)

                    st.success("Audio screening completed.")

            except Exception as e:

                st.error(
                    f"Audio analysis failed: {e}"
                )

            finally:

                if temp_path and os.path.exists(temp_path):

                    try:
                        os.remove(temp_path)

                    except PermissionError:
                        st.warning(
                            "Temporary audio file could not be removed."
                        )
