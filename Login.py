
import streamlit as st
import hmac
import logging
import uuid
from datetime import datetime, timezone

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="PhoenixBioInfoSys | Login",
    page_icon="🧬",
    layout="centered",
    initial_sidebar_state="collapsed"
)

DEG_URL = "https://phoenixbioinfosysdeg.streamlit.app/"

# ==================================================
# SESSION MANAGEMENT
# ==================================================

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# ==================================================
# SOC EVENT LOGGING
# ==================================================

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("PhoenixSOC")

def log_event(event):
    logger.info(
        "%s | Session: %s | Event: %s",
        datetime.now(timezone.utc).isoformat(),
        st.session_state.session_id,
        event
    )

if "visited" not in st.session_state:
    log_event("LOGIN_PAGE_VISITED")
    st.session_state.visited = True

# ==================================================
# CSS — INSTAGRAM-INSPIRED DESIGN
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #fafafa;
    color: #262626;
}

.block-container {
    max-width: 420px;
    padding-top: 80px;
    padding-bottom: 30px;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stForm"] {
    background-color: #ffffff;
    border: 1px solid #dbdbdb;
    border-radius: 5px;
    padding: 30px;
}

.brand-logo {
    font-family: cursive;
    font-size: 32px;
    font-weight: bold;
    text-align: center;
    background: linear-gradient(
        45deg,
        #feda75,
        #fa7e1e,
        #d62976,
        #962fbf,
        #4f5bd5
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 10px;
}

.subtitle {
    text-align: center;
    color: #737373;
    font-size: 14px;
    margin-bottom: 25px;
}

.stTextInput input {
    background-color: #fafafa;
    color: #262626;
    border: 1px solid #dbdbdb;
    border-radius: 4px;
    font-size: 13px;
    padding: 12px;
}

.stFormSubmitButton button,
.stLinkButton a {
    background-color: #0095f6 !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px;
    width: 100%;
    font-weight: 600;
}

.stFormSubmitButton button:hover,
.stLinkButton a:hover {
    background-color: #1877f2 !important;
}

.separator {
    display: flex;
    align-items: center;
    text-align: center;
    color: #737373;
    font-size: 12px;
    margin: 20px 0;
}

.separator::before,
.separator::after {
    content: '';
    flex: 1;
    border-bottom: 1px solid #dbdbdb;
}

.separator::before {
    margin-right: 15px;
}

.separator::after {
    margin-left: 15px;
}

.portal-text {
    text-align: center;
    color: #385185;
    font-size: 14px;
    font-weight: 600;
}

.footer {
    text-align: center;
    color: #737373;
    font-size: 12px;
    padding-top: 25px;
}

.success-icon {
    text-align: center;
    font-size: 55px;
    color: #22c55e;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# PART 1 — LOGIN PAGE
# ==================================================

if not st.session_state.authenticated:

    with st.form("login_form", clear_on_submit=True):

        st.markdown("""
        <div class="brand-logo">
            PhoenixBioInfoSys
        </div>

        <div class="subtitle">
            Research and Development Portal
        </div>
        """, unsafe_allow_html=True)

        username = st.text_input(
            "Test username",
            placeholder="Test username or email",
            label_visibility="collapsed"
        )

        password = st.text_input(
            "Exercise access code",
            placeholder="Exercise access code",
            type="password",
            label_visibility="collapsed"
        )

        submitted = st.form_submit_button(
            "Log in",
            use_container_width=True
        )

        st.markdown("""
        <div class="separator">OR</div>

        <div class="portal-text">
            PhoenixBioInfoSys Research Portal
        </div>
        """, unsafe_allow_html=True)

        st.caption(
            "Use assigned simulation credentials only. "
            "Do not enter your personal account password."
        )

    # ==================================================
    # PART 2 — AUTHENTICATION
    # ==================================================

    if submitted:

        log_event("LOGIN_SUBMITTED")

        try:
            accounts = st.secrets["exercise_accounts"]
        except Exception:
            st.error("Exercise accounts are not configured.")
            st.stop()

        expected = accounts.get(username.strip())

        valid = (
            expected is not None
            and hmac.compare_digest(
                password.encode("utf-8"),
                str(expected).encode("utf-8")
            )
        )

        if valid:

            st.session_state.authenticated = True

            log_event("AUTHENTICATION_SUCCESS")

            st.rerun()

        else:

            log_event("AUTHENTICATION_FAILED")

            st.error(
                "Incorrect test username or access code."
            )

# ==================================================
# PART 3 — DEG PLATFORM REDIRECTION
# ==================================================

else:

    st.markdown("""
    <div class="brand-logo">
        PhoenixBioInfoSys
    </div>

    <div class="subtitle">
        Research and Development Portal
    </div>

    <div class="success-icon">✓</div>
    """, unsafe_allow_html=True)

    st.success("Login successful!")

    st.markdown(
        "### Welcome to PhoenixBioInfoSys"
    )

    st.write(
        "You can now continue to the "
        "DEG Interpretation Platform."
    )

    st.link_button(
        "Continue to DEG Platform →",
        DEG_URL,
        use_container_width=True
    )

    if st.button(
        "Logout",
        use_container_width=True
    ):

        log_event("LOGOUT")

        st.session_state.clear()

        st.rerun()

# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">

    PhoenixBioInfoSys<br><br>

    Bioinformatics • Research • Technology<br><br>

    © 2026 PhoenixBioInfoSys

</div>
""", unsafe_allow_html=True)
e
