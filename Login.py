import streamlit as st
import hmac

st.set_page_config(
    page_title="PhoenixBioInfoSys | Login",
    page_icon="🧬",
    layout="centered"
)

# Session initialization
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

# Login interface
st.title("🧬 PhoenixBioInfoSys")
st.subheader("Research and Development Portal")
st.divider()

if not st.session_state.authenticated:

    st.markdown("### Employee Login")
    st.caption("Use your assigned exercise credentials.")

    with st.form("login_form", clear_on_submit=True):

        username = st.text_input("Employee ID")

        password = st.text_input(
            "Exercise Access Code",
            type="password"
        )

        login = st.form_submit_button(
            "Login",
            use_container_width=True
        )

    if login:

        expected = st.secrets["exercise_accounts"].get(username)

        if expected is not None and hmac.compare_digest(
            password.encode(),
            str(expected).encode()
        ):
            st.session_state.authenticated = True
            st.rerun()

        else:
            st.error("Invalid login credentials.")

else:

    st.success("Login successful!")

    st.page_link(
        "pages/deg_tool.py",
        label="Open DEG Interpretation Platform",
        icon="🧬"
    )

    if st.button("Logout"):
        st.session_state.clear()
        st.rerun()

st.divider()
st.caption("© 2026 PhoenixBioInfoSys")
