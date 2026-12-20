
import streamlit as st
from transformers import pipeline
from PIL import Image

MODEL_NAME = "capcheck/ai-image-detection"


@st.cache_resource
def load_model():
    return pipeline(
        "image-classification",
        model=MODEL_NAME,
        device=-1
    )


def image_analysis():

    st.title("🖼️ Image Forensics")
    st.write(
        "Screen images for potential AI-generated content."
    )

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png", "webp"]
    )

    if uploaded_file:

        try:
            image = Image.open(uploaded_file).convert("RGB")

            st.image(
                image,
                caption="Uploaded Image",
                use_container_width=True
            )

            if st.button("🔍 Analyze Image"):

                with st.spinner("Analyzing image..."):

                    model = load_model()
                    results = model(image, top_k=2)

                    scores = {
                        item["label"].lower(): float(item["score"])
                        for item in results
                    }

                    # Identify the model's class labels
                    fake_score = next(
                        (v for k, v in scores.items()
                         if "fake" in k or "artificial" in k
                         or "synthetic" in k),
                        None
                    )

                    real_score = next(
                        (v for k, v in scores.items()
                         if "real" in k or "human" in k),
                        None
                    )

                    st.subheader("Analysis Results")

                    if fake_score is None or real_score is None:
                        st.warning(
                            "The model returned unexpected labels. "
                            "Please check the model configuration."
                        )

                        for item in results:
                            st.write(
                                f"{item['label']}: "
                                f"{item['score'] * 100:.2f}%"
                            )

                        return

                    st.write(
                        f"**Potentially AI-generated: "
                        f"{fake_score * 100:.2f}%**"
                    )

                    st.progress(fake_score)

                    st.write(
                        f"**Real: {real_score * 100:.2f}%**"
                    )

                    st.progress(real_score)

                    # Conservative interpretation
                    difference = abs(fake_score - real_score)

                    if difference < 0.20:

                        st.warning(
                            "⚠️ Uncertain Result: The model "
                            "cannot clearly distinguish this image."
                        )

                    elif fake_score > real_score:

                        st.error(
                            "Potentially AI-generated image"
                        )

                    else:

                        st.success(
                            "More consistent with a real image"
                        )

                    st.info(
                        "This is an experimental AI screening result. "
                        "It is not proof of image authenticity. "
                        "False positives and false negatives are possible."
                    )

        except Exception as e:

            st.error(f"Image analysis failed: {e}")
