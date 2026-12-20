
import streamlit as st
import cv2
import tempfile
import os

def video_analysis():

    st.title("🎬 Video Forensics")
    st.write("Upload a video to extract and investigate frames.")

    uploaded_file = st.file_uploader(
        "Upload Video",
        type=["mp4", "avi", "mov"]
    )

    if uploaded_file:

        st.video(uploaded_file)

        if st.button("🔍 Analyze Video"):

            temp_path = None
            cap = None

            try:
                with tempfile.NamedTemporaryFile(
                    delete=False, suffix=".mp4"
                ) as temp:
                    temp.write(uploaded_file.getbuffer())
                    temp_path = temp.name

                cap = cv2.VideoCapture(temp_path)

                fps = cap.get(cv2.CAP_PROP_FPS)
                total_frames = int(
                    cap.get(cv2.CAP_PROP_FRAME_COUNT)
                )

                if not cap.isOpened() or fps <= 0 or total_frames <= 0:
                    st.error("Unable to read this video.")
                else:
                    duration = total_frames / fps

                    st.subheader("Video Information")

                    c1, c2, c3 = st.columns(3)
                    c1.metric("FPS", round(fps, 2))
                    c2.metric("Frames", total_frames)
                    c3.metric("Duration", f"{duration:.2f} sec")

                    st.subheader("Extracted Frames")

                    interval = max(1, int(fps * 2))
                    count = 0
                    frame_number = 0

                    while count < 6:
                        ret, frame = cap.read()

                        if not ret:
                            break

                        if frame_number % interval == 0:
                            frame = cv2.cvtColor(
                                frame, cv2.COLOR_BGR2RGB
                            )

                            st.image(
                                frame,
                                caption=f"Frame {frame_number}",
                                width=300
                            )
                            count += 1

                        frame_number += 1

                    st.success(
                        f"Successfully extracted {count} frames."
                    )

                    st.info(
                        "Frame extraction completed. "
                        "Deepfake classification is not implemented yet."
                    )

            except Exception as e:
                st.error(f"Video analysis failed: {e}")

            finally:
                if cap is not None:
                    cap.release()
                    cap = None

                if temp_path and os.path.exists(temp_path):
                    try:
                        os.remove(temp_path)
                    except PermissionError:
                        st.warning(
                            "Temporary file could not be removed. "
                            "Please close any application using the video."
                        )
