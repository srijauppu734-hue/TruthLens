
import streamlit as st
from PIL import Image, ExifTags
import os


def metadata_analysis():

    st.title("📋 Metadata Analysis")
    st.write("Inspect file information and available image metadata.")

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png", "webp"]
    )

    if uploaded_file:

        image = Image.open(uploaded_file)

        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True
        )

        st.subheader("File Information")

        col1, col2 = st.columns(2)

        col1.metric("File Size", f"{len(uploaded_file.getvalue()) / 1024:.2f} KB")
        col2.metric("Image Format", image.format or "Unknown")

        st.write("**Filename:**", uploaded_file.name)
        st.write("**Dimensions:**", f"{image.width} × {image.height}")
        st.write("**Color Mode:**", image.mode)

        st.subheader("EXIF Metadata")

        try:
            exif_data = image.getexif()

            if exif_data:
                metadata = {}

                for tag_id, value in exif_data.items():
                    tag_name = ExifTags.TAGS.get(tag_id, str(tag_id))
                    metadata[tag_name] = str(value)

                st.json(metadata)

            else:
                st.info("No EXIF metadata found in this image.")

        except Exception as e:
            st.error(f"Metadata extraction failed: {e}")

        st.warning(
            "Metadata can be missing, edited, or removed. "
            "It cannot independently prove whether an image is authentic."
        )
