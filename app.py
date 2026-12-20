
import streamlit as st

from image_analysis import image_analysis
from video_analysis import video_analysis
from audio_analysis import audio_analysis
from metadata_analysis import metadata_analysis


# PAGE CONFIGURATION
st.set_page_config(
    page_title="TruthLens | Media Forensics",
    page_icon="🔍",
    layout="wide"
)


# PROFESSIONAL DARK THEME
st.markdown("""
<style>

/* Main background */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
section[data-testid="stMain"] {
    background-color: #0b1220 !important;
    color: #f1f5f9 !important;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111c30 !important;
    border-right: 1px solid #26364f;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

[data-testid="stSidebar"] h1 {
    color: #38bdf8 !important;
    font-size: 27px;
}

[data-testid="stSidebar"] p {
    color: #94a3b8 !important;
}

/* Headings */
h1, h2, h3 {
    color: #f8fafc !important;
    font-weight: 700 !important;
}

h1 {
    font-size: 36px !important;
}

h2 {
    font-size: 26px !important;
}

h3 {
    font-size: 21px !important;
}

/* Normal text */
.stApp p,
.stApp label {
    color: #cbd5e1;
}

/* Navigation radio buttons */
[data-testid="stRadio"] label {
    background-color: transparent;
    border-radius: 8px;
    padding: 7px;
}

[data-testid="stRadio"] label:hover {
    background-color: #26364f;
}

/* Dashboard metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #192943, #142238);
    border: 1px solid #30445f;
    padding: 20px;
    border-radius: 14px;
}

[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
}

[data-testid="stMetricValue"] {
    color: #38bdf8 !important;
    font-size: 30px !important;
}

/* Feature cards */
.feature-card {
    background: linear-gradient(145deg, #192943, #142238);
    border: 1px solid #30445f;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 18px;
    min-height: 125px;
}

.feature-card h3 {
    color: #38bdf8 !important;
    font-size: 19px !important;
    margin-bottom: 12px;
}

.feature-card p {
    color: #cbd5e1 !important;
    font-size: 15px;
}

/* File uploader */
[data-testid="stFileUploader"] section {
    background-color: #17243a !important;
    border: 1px dashed #475569 !important;
    border-radius: 12px;
}

[data-testid="stFileUploader"] section * {
    color: #e2e8f0 !important;
}

/* Buttons */
.stButton button {
    background-color: #2563eb !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    padding: 9px 20px !important;
    font-weight: 600 !important;
}

.stButton button:hover {
    background-color: #1d4ed8 !important;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #17243a !important;
    color: white !important;
    border: 1px solid #475569 !important;
}

/* Select boxes */
[data-baseweb="select"] > div {
    background-color: #17243a !important;
    color: white !important;
}

/* Dividers */
hr {
    border-color: #30445f !important;
}

/* Success and warning messages */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Top header */
[data-testid="stHeader"] {
    background-color: #0b1220 !important;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# SIDEBAR NAVIGATION
st.sidebar.title("🔍 TruthLens")
st.sidebar.caption("DETECT. INVESTIGATE. VERIFY.")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Image Analysis",
        "Video Analysis",
        "Audio Analysis",
        "Metadata Analysis",
        "Reports"
    ]
)

st.sidebar.divider()

st.sidebar.caption("AI-POWERED MEDIA FORENSICS")
st.sidebar.caption("TruthLens Project | 2026")


# DASHBOARD
if page == "Dashboard":

    st.title("🔍 TruthLens Dashboard")

    st.markdown(
        "<p style='color:#94a3b8;font-size:16px;'>"
        "Welcome to your AI-powered digital media investigation platform."
        "</p>",
        unsafe_allow_html=True
    )

    st.divider()

    # DASHBOARD STATISTICS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Analysis", "0")
    col2.metric("Images", "0")
    col3.metric("Videos", "0")
    col4.metric("Audio Files", "0")

    st.write("")

    st.subheader("Platform Features")

    # FEATURE CARDS
    c1, c2 = st.columns(2)

    with c1:

        st.markdown("""
        <div class="feature-card">
            <h3>🖼️ Image Analysis</h3>
            <p>Screen images for potential AI-generated
            and manipulated content.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h3>🎬 Video Analysis</h3>
            <p>Extract video frames and inspect
            important visual information.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:

        st.markdown("""
        <div class="feature-card">
            <h3>🎧 Audio Analysis</h3>
            <p>Examine audio signals, waveforms
            and frequency patterns.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h3>📁 Metadata Analysis</h3>
            <p>Inspect image properties and
            available EXIF metadata.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div style="
        background:#102d46;
        border:1px solid #2563eb;
        padding:18px;
        border-radius:12px;
        color:#bfdbfe;
    ">
        <b>🔍 TruthLens Investigation Platform</b><br>
        <span style="color:#cbd5e1;">
        Detect. Investigate. Verify.
        </span>
    </div>
    """, unsafe_allow_html=True)


# IMAGE ANALYSIS
elif page == "Image Analysis":
    image_analysis()


# VIDEO ANALYSIS
elif page == "Video Analysis":
    video_analysis()


# AUDIO ANALYSIS
elif page == "Audio Analysis":
    audio_analysis()


# METADATA ANALYSIS
elif page == "Metadata Analysis":
    metadata_analysis()


# REPORTS
elif page == "Reports":

    st.title("📊 Forensic Reports")

    st.markdown(
        "Review your media investigation results here."
    )

    st.info(
        "Report generation will be added in the next development stage."
    )
