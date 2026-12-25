import base64
import json
import os
import random
import re
import requests
import streamlit as st

st.set_page_config(
    page_title="Hostel Scam Shield",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

API_KEY = os.getenv("DETECTIF_API_KEY")
HEADERS = {"Authorization": f"Bearer {API_KEY}"}
BASE_URL = "https://platform.detectif.ai/v1"
PROFILE_FILE = "profile.json"
LOGO_PATH = "assets/architecture.png"

FALLBACK_QUESTIONS = [
    "What is our pet's nickname?",
    "Where did we eat before my train to Bengaluru?",
    "What color was my childhood bicycle?"
]


def get_base64_image(image_path: str) -> str:
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            b64_data = base64.b64encode(img_file.read()).decode("utf-8")
            return f"data:image/jpeg;base64,{b64_data}"
    return ""


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;0,800;0,900;1,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

html, body, .stApp, p, label, input, textarea, button {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    color: #231F1D;
}

[data-testid="stIconMaterial"],
[data-testid="stExpanderToggleIcon"],
.material-symbols-rounded,
.material-icons {
    font-family: 'Material Symbols Rounded', 'Material Icons' !important;
}

h1, h2, h3, .serif-heading, .serif-display, .quote-serif {
    font-family: 'Playfair Display', Georgia, serif !important;
    letter-spacing: -0.015em;
    color: #231F1D !important;
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Warm cream background with subtle stationery dot texture */
.stApp {
    background-color: #F7F3EB !important;
    background-image: radial-gradient(rgba(154, 63, 41, 0.04) 1px, transparent 0);
    background-size: 24px 24px;
}

/* Keep content centered with breathing room on all screens */
.block-container {
    max-width: 1120px !important;
    padding: 2rem 2rem 3.5rem 2rem !important;
}

/* Calm fade-up entrance */
@keyframes softFadeUp {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.ed-masthead, div[data-testid="stHorizontalBlock"] {
    animation: softFadeUp 0.5s ease-out both;
}

/* Masthead / Header */
.ed-masthead {
    display: flex;
    justify-content: center;
    align-items: center;
    flex-wrap: wrap;
    gap: 1rem;
    padding-bottom: 1.25rem;
    margin-bottom: 1.4rem;
    border-bottom: 1px solid #E2DBD0;
}
.ed-brand-wrap {
    display: flex;
    align-items: center;
    gap: 1.15rem;
}
.ed-logo {
    width: 78px;
    height: 78px;
    object-fit: cover;
    border-radius: 14px;
    border: 1px solid #E2DBD0;
    transition: transform 0.35s ease, box-shadow 0.35s ease;
}
.ed-logo:hover {
    transform: scale(1.04) rotate(-1.5deg);
    box-shadow: 0 8px 20px rgba(154, 63, 41, 0.14);
}
.ed-brand {
    font-family: 'Playfair Display', Georgia, serif !important;
    font-size: 3.4rem !important;
    font-weight: 900 !important;
    letter-spacing: -0.025em;
    line-height: 1.02;
    color: #231F1D !important;
    margin: 0;
}
.ed-kicker {
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    color: #9B4230 !important;
    margin-bottom: 0.25rem;
}
.ed-sub {
    font-size: 1.05rem !important;
    color: #6E655F !important;
    margin: 0.4rem 0 0 0;
    line-height: 1.45;
}
.ed-card-sub {
    font-size: 0.9rem;
    color: #6E655F !important;
    margin: 0.3rem 0 0 0;
    line-height: 1.5;
}

/* Cards */
.ed-card {
    background: #FDFBF7;
    border: 1px solid #E2DBD0;
    border-radius: 12px;
    padding: 1.45rem 1.6rem;
    margin-bottom: 1rem;
    box-shadow: 0 2px 10px rgba(35, 31, 29, 0.03);
}
.ed-card-sand {
    background: #F1ECE1;
    border: 1px solid #DDD4C5;
    border-radius: 12px;
    padding: 1.35rem 1.5rem;
    margin-bottom: 1rem;
}
.ed-card-blush {
    background: #F9EAE6;
    border: 1px solid #E8C7BE;
    border-radius: 12px;
    padding: 1.45rem 1.6rem;
    margin-bottom: 1rem;
}
.ed-card-sage {
    background: #EBF2EE;
    border: 1px solid #C5D9CE;
    border-radius: 12px;
    padding: 1.35rem 1.5rem;
    margin-bottom: 1rem;
}

/* Status pills */
.protected-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: #EBF2EE;
    border: 1px solid #C5D9CE;
    color: #2D543E !important;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 0.3rem 0.85rem;
    border-radius: 999px;
}
.unprotected-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: #F9EAE6;
    border: 1px solid #E8C7BE;
    color: #9B4230 !important;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 0.3rem 0.85rem;
    border-radius: 999px;
}

/* Verdict banners with crisp white headings */
.verdict-terracotta,
.verdict-sage,
.verdict-amber {
    color: #FDFBF7 !important;
    border-radius: 12px;
    padding: 1.45rem 1.6rem;
    margin-bottom: 1rem;
}
.verdict-terracotta { background: #9B4230; }
.verdict-sage { background: #3C6E52; }
.verdict-amber { background: #9A5B25; }

.verdict-terracotta h1, .verdict-terracotta h2, .verdict-terracotta h3,
.verdict-sage h1, .verdict-sage h2, .verdict-sage h3,
.verdict-amber h1, .verdict-amber h2, .verdict-amber h3 {
    color: #FDFBF7 !important;
}

.verdict-danger {
    background: #A62626;
    color: #FDFBF7 !important;
    border-left: 6px solid #721313;
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
    box-shadow: 0 6px 18px rgba(166, 38, 38, 0.22);
}

/* Dial warden button */
a.dial-warden-btn {
    display: block;
    width: 100%;
    background-color: #3C6E52;
    color: #FDFBF7 !important;
    text-align: center;
    text-decoration: none !important;
    padding: 0.8rem 1rem;
    border-radius: 8px;
    font-weight: 700;
    font-size: 0.94rem;
}
a.dial-warden-btn:hover {
    background-color: #2E5740;
}

/* Text inputs locked to crisp white (even on focus or browser autofill) */
.stTextInput > div > div > input,
div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea,
input:-webkit-autofill,
input:-webkit-autofill:hover,
input:-webkit-autofill:focus,
input:-webkit-autofill:active {
    background-color: #FFFFFF !important;
    color: #231F1D !important;
    -webkit-text-fill-color: #231F1D !important;
    -webkit-box-shadow: 0 0 0 1000px #FFFFFF inset !important;
    box-shadow: 0 0 0 1000px #FFFFFF inset !important;
    border: 1px solid #D8CFC2 !important;
    border-radius: 8px !important;
    padding: 0.65rem 0.9rem !important;
    font-size: 0.93rem !important;
}
.stTextInput > div > div > input::placeholder {
    color: #9A9088 !important;
}
div[data-baseweb="input"]:focus-within,
div[data-baseweb="textarea"]:focus-within {
    border-color: #7D746D !important;
    box-shadow: none !important;
}
label, .stTextInput label, .stTextArea label, .stAudioInput label, .stFileUploader label {
    color: #231F1D !important;
    font-size: 0.94rem !important;
    font-weight: 600 !important;
}

/* Primary buttons */
.stButton > button {
    background-color: #9B4230 !important;
    color: #FDFBF7 !important;
    border: 1px solid #9B4230 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 0.98rem !important;
    min-height: 48px !important;
    padding: 0.7rem 1.25rem !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease, background-color 0.2s ease !important;
}
.stButton > button:hover {
    background-color: #7D3324 !important;
    border-color: #7D3324 !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(154, 63, 41, 0.18) !important;
}
.stButton > button:active {
    transform: translateY(0);
}
.stButton > button p {
    color: #FDFBF7 !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.6rem;
    background-color: #EFE9DD !important;
    border: 1px solid #E2DBD0 !important;
    border-radius: 12px !important;
    padding: 0.4rem !important;
    margin-bottom: 1.5rem;
}
.stTabs [data-baseweb="tab"] {
    background-color: transparent !important;
    border-radius: 8px !important;
    padding: 0.6rem 1.25rem !important;
    border: none !important;
    transition: all 0.2s ease;
}
.stTabs [data-baseweb="tab"] p {
    color: #6E655F !important;
    font-size: 0.98rem !important;
    font-weight: 600 !important;
}
.stTabs [aria-selected="true"] {
    background-color: #FDFBF7 !important;
    box-shadow: 0 2px 6px rgba(35, 31, 29, 0.07) !important;
}
.stTabs [aria-selected="true"] p {
    color: #231F1D !important;
    font-weight: 700 !important;
}
.stTabs [data-baseweb="tab-highlight"] {
    display: none !important;
}

/* Warm cream audio recorder bar */
[data-testid="stAudioInput"],
[data-testid="stAudioInput"] > div,
[data-testid="stAudioInput"] > div > div {
    background-color: #EFE6DA !important;
    border-radius: 12px !important;
}

[data-testid="stAudioInput"] > div {
    border: 1px solid #DFD2C3 !important;
    position: relative !important;
    overflow: hidden !important;
}

[data-testid="stAudioInput"] span,
[data-testid="stAudioInput"] p,
[data-testid="stAudioInput"] [data-testid="stAudioInputWaveTimeDisplay"] {
    background-color: transparent !important;
    color: #231F1D !important;
}

[data-testid="stAudioInput"] button {
    background-color: transparent !important;
    color: #231F1D !important;
    border: none !important;
}

[data-testid="stAudioInput"] button svg {
    fill: #231F1D !important;
    color: #231F1D !important;
}

[data-testid="stAudioInput"] button:hover {
    background-color: rgba(154, 63, 41, 0.12) !important;
}

/* Smooth moving horizontal line along the bottom of the audio bar */
@keyframes micSlide {
    0% {
        transform: translateX(-100%);
    }
    100% {
        transform: translateX(300%);
    }
}

/* Subtle idle line */
[data-testid="stAudioInput"] > div::after {
    content: "";
    position: absolute;
    bottom: 0;
    left: 0;
    height: 3px;
    width: 100%;
    background: rgba(155, 66, 48, 0.18);
    border-radius: 0 0 12px 12px;
}

/* Animated moving terracotta line when clicked/recording */
[data-testid="stAudioInput"] > div:focus-within::before,
[data-testid="stAudioInput"] > div:has(button[aria-label*="Stop"])::before,
[data-testid="stAudioInput"] > div:has(button[aria-label*="stop"])::before {
    content: "";
    position: absolute;
    bottom: 0;
    left: 0;
    height: 3px;
    width: 35%;
    background: linear-gradient(90deg, transparent, #9B4230, transparent);
    animation: micSlide 1.6s ease-in-out infinite;
    z-index: 2;
}
/* File uploader */
[data-testid="stFileUploaderDropzone"] {
    background-color: #FDFBF7 !important;
    border: 1px dashed #C9BFB0 !important;
    border-radius: 10px !important;
}
[data-testid="stFileUploaderDropzone"] button {
    background-color: #F1ECE1 !important;
    color: #231F1D !important;
    border: 1px solid #D8CFC2 !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background-color: #FDFBF7 !important;
    border: 1px solid #E2DBD0 !important;
    border-radius: 10px !important;
}

/* 1. Remove the beige background behind the "Verify Caller Voice" label */
[data-testid="stAudioInput"] {
    background-color: transparent !important;
}

/* 2. Make the "200MB per file • WAV, MP3, M4A" hint readable */
[data-testid="stFileUploaderDropzone"] small,
[data-testid="stFileUploaderDropzone"] span {
    color: #6E655F !important;
}
</style>
""", unsafe_allow_html=True)


def make_valid_speaker_id(name: str) -> str:
    clean = re.sub(r"[^A-Za-z0-9_-]", "", (name or "student").strip().lower().replace(" ", "_"))
    clean = clean[:40] or "student"
    return f"{clean}_{random.randint(1000, 9999)}"


def load_profile():
    default_profile = {
        "speaker_id": None,
        "student_name": "",
        "warden_phone": "",
        "questions": ["", "", ""]
    }
    if os.path.exists(PROFILE_FILE):
        try:
            with open(PROFILE_FILE, "r", encoding="utf-8") as f:
                saved = json.load(f)
                default_profile.update(saved)
        except Exception:
            pass
    return default_profile


def save_profile(profile_data):
    with open(PROFILE_FILE, "w", encoding="utf-8") as f:
        json.dump(profile_data, f, indent=2)


if "profile" not in st.session_state:
    st.session_state.profile = load_profile()
if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False
if "last_results" not in st.session_state:
    st.session_state.last_results = {}
if "memory_status" not in st.session_state:
    st.session_state.memory_status = None

profile = st.session_state.profile
logo_src = get_base64_image(LOGO_PATH)
logo_html = f'<img src="{logo_src}" class="ed-logo" alt="Hostel Scam Shield Logo" />' if logo_src else ""

st.markdown(f"""
<div class="ed-masthead" style="justify-content: center;">
<div class="ed-brand-wrap">
{logo_html}
<div>
<div class="ed-brand">Hostel Scam Shield</div>
<div class="ed-sub">A familiar voice is not proof. Build your family's second line of defence.</div>
</div>
</div>
</div>
""", unsafe_allow_html=True)

if not API_KEY:
    st.markdown("""
<div class="verdict-terracotta">
<b>Verification temporarily unavailable:</b> Please use your private memory prompts below to verify the caller.
</div>
""", unsafe_allow_html=True)

tab1, tab2 = st.tabs(["01  Student Setup", "02  Parent Home & Live Caller Check"])

with tab1:
    col1, col2 = st.columns([1, 1.05], gap="large")

    with col1:
        st.markdown("""
<div style="margin-bottom:1rem;">
<div class="ed-kicker">STUDENT SETUP / YOUR FAMILY SAFETY KIT</div>
<h2 class="serif-heading" style="font-size:2rem; margin:0;">Student Setup</h2>
<p class="ed-card-sub">Register your emergency warden number and baseline voiceprint so your parents can verify you under pressure.</p>
</div>
""", unsafe_allow_html=True)

        name_input = st.text_input(
            "Student Name",
            value=profile.get("student_name", ""),
            placeholder="e.g., Neharika"
        )
        warden_input = st.text_input(
            "Hostel Warden Emergency Phone",
            value=profile.get("warden_phone", ""),
            placeholder="e.g., +91 98765 43210"
        )

        st.markdown("""
<div class="ed-card-sand" style="margin-top:1rem;">
<h3 class="serif-heading" style="font-size:1.25rem; margin:0 0 0.25rem 0;">Step 1: Enroll Student Voiceprint (Eidos)</h3>
<p class="ed-card-sub" style="margin:0;">Speak naturally in a quiet place for 6–10 seconds without long pauses.</p>
</div>
""", unsafe_allow_html=True)

        enroll_audio = st.audio_input("Record 10s Voice Sample", key="enroll_mic")

    with col2:
        st.markdown("""
<div style="margin-bottom:1rem;">
<div class="ed-kicker">HUMAN-IN-THE-LOOP CHALLENGE</div>
<h2 class="serif-heading" style="font-size:2rem; margin:0;">Step 2: Set 3 Private Memory Prompts</h2>
<p class="ed-card-sub">Choose details only your family would know. Keep the answers off social media.</p>
</div>
""", unsafe_allow_html=True)

        q1 = st.text_input(
            "Prompt 1",
            value=profile["questions"][0],
            placeholder="What is our pet's nickname?"
        )
        q2 = st.text_input(
            "Prompt 2",
            value=profile["questions"][1],
            placeholder="Where did we eat before my train to Bengaluru?"
        )
        q3 = st.text_input(
            "Prompt 3",
            value=profile["questions"][2],
            placeholder="What color was my childhood bicycle?"
        )

        st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
        b_save, b_reset = st.columns([2.6, 1])
        with b_save:
            save_clicked = st.button("Save & Lock Profile", use_container_width=True)
        with b_reset:
            reset_clicked = st.button("Reset Form", use_container_width=True)

        if reset_clicked:
            if os.path.exists(PROFILE_FILE):
                os.remove(PROFILE_FILE)
            st.session_state.profile = load_profile()
            st.session_state.analysis_done = False
            st.session_state.last_results = {}
            st.rerun()

        if save_clicked:
            profile["student_name"] = name_input.strip()
            profile["warden_phone"] = warden_input.strip()
            profile["questions"] = [q1.strip(), q2.strip(), q3.strip()]
            curr_student = profile["student_name"] or "Student"

            if enroll_audio is not None:
                with st.spinner("Enrolling baseline voiceprint with Eidos..."):
                    try:
                        generated_spk_id = make_valid_speaker_id(curr_student)
                        res = requests.post(
                            f"{BASE_URL}/speakers/enroll",
                            headers=HEADERS,
                            data={"speaker_id": generated_spk_id},
                            files={"file": ("enroll.wav", enroll_audio.getvalue(), "audio/wav")},
                            timeout=30
                        )
                        data = res.json()

                        if res.status_code >= 400 or "error" in data:
                            err_msg = data.get("error", {}).get("message", "Enrollment failed.")
                            st.markdown(f"""
<div class="verdict-terracotta">
<b>Enrollment Error:</b> {err_msg}
</div>
""", unsafe_allow_html=True)
                        else:
                            spk_id = (
                                data.get("speaker_id")
                                or data.get("result", {}).get("speaker_id")
                                or generated_spk_id
                            )
                            profile["speaker_id"] = spk_id
                            save_profile(profile)
                            st.markdown(f"""
<div class="verdict-sage">
<b>Profile Locked &amp; Voiceprint Enrolled for {curr_student}</b><br>
<span style="font-size:0.85rem; opacity:0.92;">Biometric ID: {spk_id}</span>
</div>
""", unsafe_allow_html=True)

                    except Exception as e:
                        st.markdown(f"""
<div class="verdict-terracotta"><b>Connection Error:</b> {e}</div>
""", unsafe_allow_html=True)
            else:
                save_profile(profile)
                st.markdown(f"""
<div class="verdict-sage">
<b>Saved profile &amp; private prompts for {curr_student}.</b>
</div>
""", unsafe_allow_html=True)

        if profile.get("speaker_id"):
            st.markdown(f"""
<div class="ed-card-sand" style="margin-top:0.8rem;">
<div class="ed-kicker">ACTIVE VOICEPRINT STATUS</div>
<div style="font-size:0.9rem; font-weight:700; color:#2D543E;">● Protected: {profile.get('student_name') or 'Student'} <span style="font-weight:400; color:#6E655F;">(ID: {profile['speaker_id']})</span></div>
</div>
""", unsafe_allow_html=True)

with tab2:
    curr_student = profile.get("student_name") or "Neharika"
    curr_warden = profile.get("warden_phone") or "+91 98765 43210"
    clean_warden_tel = re.sub(r"[^0-9+]", "", curr_warden)

    pill_html = (
        f'<span class="protected-pill">● Protected: {curr_student}</span>'
        if profile.get("speaker_id")
        else '<span class="unprotected-pill">● Voiceprint Not Enrolled Yet</span>'
    )

    left_p, right_p = st.columns([1, 1.15], gap="large")

    with left_p:
        st.markdown(f"""
<div style="margin-bottom:0.8rem;">
<div class="ed-kicker">FAMILY PROTECTION / 02</div>
<h2 class="serif-heading" style="font-size:1.95rem; margin:0 0 0.45rem 0;">Welcome, Parent</h2>
{pill_html}
</div>

<div class="ed-card-blush">
<div class="ed-kicker">PAUSE. VERIFY. PROTECT.</div>
<h3 class="serif-heading" style="font-size:1.45rem; margin:0 0 0.4rem 0;">Got an Urgent Call About Your Child?</h3>
<p class="ed-card-sub" style="color:#4A3F3B !important; margin:0;">
Stay calm. Don't send UPI money yet. Put the call on speaker and record 15–20 seconds of continuous speech.
</p>
</div>
""", unsafe_allow_html=True)

        call_mic = st.audio_input("Verify Caller Voice (15–20s continuous speech)", key="call_mic")
        call_upload = st.file_uploader(
            "Upload WhatsApp Voice Note (.wav / .mp3 / .m4a)",
            type=["wav", "mp3", "m4a"]
        )

        audio_bytes = None
        filename = "caller.wav"
        if call_mic is not None:
            audio_bytes = call_mic.getvalue()
        elif call_upload is not None:
            audio_bytes = call_upload.getvalue()
            filename = call_upload.name

        if st.button("Stop & Run AI Check", use_container_width=True):
            if audio_bytes is None:
                st.markdown("""
<div class="verdict-amber">
<b>No Audio Captured:</b> Please record or upload at least 6 seconds of the caller's voice first.
</div>
""", unsafe_allow_html=True)
            else:
                with st.spinner("Analyzing voice authenticity & speaker identity..."):
                    try:
                        aletheia_res = requests.post(
                            f"{BASE_URL}/deepfake/detect",
                            headers=HEADERS,
                            files={"file": (filename, audio_bytes, "audio/wav")},
                            timeout=30
                        ).json()

                        eidos_res = {}
                        if profile.get("speaker_id"):
                            eidos_res = requests.post(
                                f"{BASE_URL}/speakers/verify",
                                headers=HEADERS,
                                data={"speaker_id": profile["speaker_id"]},
                                files={"file": (filename, audio_bytes, "audio/wav")},
                                timeout=30
                            ).json()

                        valid_questions = [q for q in profile["questions"] if q.strip()] or FALLBACK_QUESTIONS
                        chosen_q = random.choice(valid_questions)

                        st.session_state.last_results = {
                            "aletheia": aletheia_res,
                            "eidos": eidos_res,
                            "question": chosen_q
                        }
                        st.session_state.analysis_done = True
                        st.session_state.memory_status = None

                    except Exception as e:
                        st.markdown(f"""
<div class="verdict-terracotta"><b>Verification Error:</b> {e}</div>
""", unsafe_allow_html=True)

        st.markdown(f"""
<div class="ed-card-sand" style="margin-top:0.9rem;">
<h3 class="serif-heading" style="font-size:1.3rem; margin:0 0 0.35rem 0;">A voice can be copied. A memory is harder.</h3>
<p class="ed-card-sub" style="margin:0;">
Even if it sounds like {curr_student}, call her or the hostel warden on a saved number before taking action. Do not share an OTP, UPI PIN, or bank details.
</p>
</div>
""", unsafe_allow_html=True)

    with right_p:
        if not (st.session_state.analysis_done and st.session_state.last_results):
            st.markdown("""
<div class="ed-card" style="min-height:475px; display:flex; flex-direction:column; justify-content:center;">
<div class="ed-kicker">VERIFICATION RESULT / LIVE TRIAGE</div>
<h2 class="serif-heading" style="font-size:1.95rem; margin:0 0 0.6rem 0;">Listen. Capture. Check.</h2>
<p class="ed-card-sub" style="font-size:0.95rem;">
You don't have to decide under pressure. Once you capture 15 seconds of caller audio on the left, this panel will show:
</p>
<div style="margin-top:1.15rem; border-top:1px solid #E2DBD0; padding-top:1rem;">
<div style="margin-bottom:0.8rem;">
<b style="color:#231F1D;">1. Aletheia Deepfake Check</b><br>
<span style="font-size:0.85rem; color:#6E655F;">Detects synthetic voice-cloning artifacts in milliseconds.</span>
</div>
<div style="margin-bottom:0.8rem;">
<b style="color:#231F1D;">2. Eidos Voiceprint Match</b><br>
<span style="font-size:0.85rem; color:#6E655F;">Compares the caller against your child's enrolled baseline voice.</span>
</div>
<div>
<b style="color:#231F1D;">3. Private Family Memory Prompt</b><br>
<span style="font-size:0.85rem; color:#6E655F;">Gives you a secret question to ask the caller live before any transfer.</span>
</div>
</div>
</div>
""", unsafe_allow_html=True)
        else:
            aletheia_res = st.session_state.last_results["aletheia"]
            eidos_res = st.session_state.last_results["eidos"]
            chosen_q = st.session_state.last_results["question"]

            if "error" in aletheia_res:
                err_detail = aletheia_res["error"].get("message", "Recording too short.")
                st.markdown(f"""
<div class="verdict-amber">
<div class="serif-heading" style="font-size:1.45rem; font-weight:700; color:#FDFBF7 !important;">Recording Too Short</div>
<div style="margin-top:0.35rem; font-size:0.9rem; color:#FDFBF7;">{err_detail} Please record 6–15 seconds of continuous speech without pauses.</div>
</div>
""", unsafe_allow_html=True)
            else:
                a_result = aletheia_res.get("result", {})
                verdict = str(a_result.get("verdict", "unknown")).lower()
                is_synthetic = bool(a_result.get("is_synthetic", False))
                ai_score = float(a_result.get("score", 0.0))
                ai_pct = round(ai_score * 100)
                human_pct = round((1.0 - ai_score) * 100)

                e_result = eidos_res.get("result", eidos_res) if isinstance(eidos_res, dict) else {}
                e_matched = e_result.get("verified")
                if e_matched is None:
                    e_matched = e_result.get("match")
                if e_matched is None and "verdict" in e_result:
                    e_matched = str(e_result["verdict"]).lower() in ["match", "verified", "same", "true"]
                e_score = e_result.get("similarity") or e_result.get("score") or e_result.get("confidence")

                st.markdown("""
<div class="ed-kicker">VERIFICATION RESULT</div>
<h2 class="serif-heading" style="font-size:2rem; margin:0 0 0.85rem 0;">Pause the payment.</h2>
""", unsafe_allow_html=True)

                if is_synthetic or verdict in ["fake", "synthetic", "ai"]:
                    st.markdown(f"""
<div class="verdict-terracotta">
<div style="font-size:0.72rem; font-weight:700; letter-spacing:0.12em; text-transform:uppercase; opacity:0.9;">HIGH SCAM RISK</div>
<div class="serif-heading" style="font-size:1.55rem; font-weight:700; color:#FDFBF7 !important; margin-top:0.2rem;">
AI Voice Clone Detected (Treat as Unverified)
</div>
<div style="font-size:0.9rem; margin-top:0.35rem; opacity:0.95;">
Synthetic speech artifacts detected ({ai_pct}% AI likelihood). Hang up and call the hostel warden.
</div>
</div>
""", unsafe_allow_html=True)
                elif e_matched is False:
                    st.markdown(f"""
<div class="verdict-amber">
<div style="font-size:0.72rem; font-weight:700; letter-spacing:0.12em; text-transform:uppercase; opacity:0.9;">UNVERIFIED CALLER</div>
<div class="serif-heading" style="font-size:1.55rem; font-weight:700; color:#FDFBF7 !important; margin-top:0.2rem;">
Voice Does Not Match {curr_student}
</div>
<div style="font-size:0.9rem; margin-top:0.35rem; opacity:0.95;">
Voice is human, but does NOT match {curr_student}'s enrolled voiceprint.
</div>
</div>
""", unsafe_allow_html=True)
                else:
                    st.markdown(f"""
<div class="verdict-sage">
<div style="font-size:0.72rem; font-weight:700; letter-spacing:0.12em; text-transform:uppercase; opacity:0.9;">ACOUSTIC CHECK PASSED</div>
<div class="serif-heading" style="font-size:1.55rem; font-weight:700; color:#FDFBF7 !important; margin-top:0.2rem;">
Genuine Human Voice Detected
</div>
<div style="font-size:0.9rem; margin-top:0.35rem; opacity:0.95;">
{human_pct}% natural speech. Confirm with the private memory question below before taking action.
</div>
</div>
""", unsafe_allow_html=True)

                c_left, c_right = st.columns(2)
                with c_left:
                    is_real = not is_synthetic and verdict == "real"
                    stat_color = "#3C6E52" if is_real else "#9B4230"
                    main_stat = f"{human_pct}%" if is_real else f"{ai_pct}%"
                    sub_label = "Natural Human" if is_real else "AI-Generated"
                    sub_desc = "No synthetic artifacts found" if is_real else "Synthetic artifacts detected"
                    st.markdown(f"""
<div class="ed-card">
<div style="font-size:0.8rem; font-weight:700; color:#231F1D;">Aletheia Deepfake Check</div>
<div class="serif-heading" style="font-size:2rem; font-weight:800; color:{stat_color} !important; margin:0.35rem 0;">{main_stat}</div>
<div style="font-size:0.85rem; font-weight:700; color:{stat_color};">{sub_label}</div>
<div style="font-size:0.78rem; color:#6E655F; margin-top:0.2rem;">{sub_desc}</div>
</div>
""", unsafe_allow_html=True)

                with c_right:
                    if not profile.get("speaker_id"):
                        e_big, e_stat, e_desc, e_col = "—", "Not Enrolled", "Enroll voiceprint in Tab 01", "#6E655F"
                    elif "error" in eidos_res:
                        e_big, e_stat, e_desc, e_col = "—", "Unverified", "A voice match is not proof of identity", "#6E655F"
                    else:
                        if isinstance(e_score, (int, float)):
                            pct_val = round(float(e_score) * 100) if e_score <= 1 else min(round(float(e_score)), 100)
                            e_big = f"{pct_val}%"
                        else:
                            e_big = "Match" if e_matched else "—"
                        e_stat = "Verified Match" if e_matched else ("Unverified" if e_matched is False else "Checked")
                        e_desc = "A voice match is not proof of identity"
                        e_col = "#3C6E52" if e_matched else "#9B4230"

                    st.markdown(f"""
<div class="ed-card">
<div style="font-size:0.8rem; font-weight:700; color:#231F1D;">Eidos Voiceprint Match</div>
<div class="serif-heading" style="font-size:2rem; font-weight:800; color:{e_col} !important; margin:0.35rem 0;">{e_big}</div>
<div style="font-size:0.85rem; font-weight:700; color:#231F1D;">{e_stat}</div>
<div style="font-size:0.78rem; color:#6E655F; margin-top:0.2rem;">{e_desc}</div>
</div>
""", unsafe_allow_html=True)

                st.markdown(f"""
<div class="ed-card-sand">
<div class="ed-kicker">VERIFY WITH A PRIVATE MEMORY</div>
<h3 class="serif-heading" style="font-size:1.35rem; margin:0.2rem 0;">Ask the caller, not the internet.</h3>
<div class="quote-serif" style="font-size:1.3rem; font-weight:700; margin:0.4rem 0;">
"{chosen_q}"
</div>
<div style="font-size:0.82rem; color:#6E655F;">Don't reveal the answer or offer clues.</div>
</div>
""", unsafe_allow_html=True)

                btn_wrong, btn_right = st.columns(2)
                with btn_wrong:
                    if st.button("Wrong answer / no answer", use_container_width=True):
                        st.session_state.memory_status = "failed"
                with btn_right:
                    if st.button("Answer matches", use_container_width=True):
                        st.session_state.memory_status = "passed"

                if st.session_state.memory_status == "failed":
                    st.markdown(f"""
<div class="verdict-danger" style="margin-top:0.8rem;">
<b>HANG UP IMMEDIATELY:</b> Do not transfer money. Call {curr_student} or the hostel warden on a saved number.
</div>
""", unsafe_allow_html=True)
                elif st.session_state.memory_status == "passed":
                    st.markdown(f"""
<div class="verdict-sage" style="margin-top:0.8rem;">
<b>Identity Confirmed:</b> Both voice check and private family memory verified for {curr_student}.
</div>
""", unsafe_allow_html=True)

                st.markdown(f"""
<div class="ed-card-sage" style="margin-top:0.9rem;">
<div style="font-size:0.86rem; font-weight:700; color:#231F1D;">Your safest next step</div>
<p class="ed-card-sub" style="margin:0.2rem 0 0.65rem 0;">
Hang up. Call {curr_student} or the hostel warden using a number you already trust — not one the caller gives you.
</p>
<a href="tel:{clean_warden_tel}" class="dial-warden-btn">
Contact Hostel Warden: {curr_warden}
</a>
</div>
""", unsafe_allow_html=True)
