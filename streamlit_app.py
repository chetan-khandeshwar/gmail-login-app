import streamlit as st
from streamlit_oauth import OAuth2Component
import requests
import json
import base64

st.set_page_config(page_title="Gmail Login App", page_icon="🔐")

# OAuth config
AUTHORIZE_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
REFRESH_TOKEN_URL = "https://oauth2.googleapis.com/token"
REVOKE_TOKEN_URL = "https://oauth2.googleapis.com/revoke"
SCOPE = "openid email profile"
REDIRECT_URI = st.secrets["redirect_uri"]
CLIENT_ID = st.secrets["google_client_id"]
CLIENT_SECRET = st.secrets["google_client_secret"]

oauth2 = OAuth2Component(
    CLIENT_ID, CLIENT_SECRET, AUTHORIZE_URL, TOKEN_URL, REFRESH_TOKEN_URL, REVOKE_TOKEN_URL
)

if "token" not in st.session_state:
    st.session_state.token = None

if st.session_state.token is None:
    st.title("🔐 Welcome")
    st.write("Please log in with your Google account to continue.")

    result = oauth2.authorize_button(
        name="Login with Gmail",
        icon="https://www.google.com/favicon.ico",
        redirect_uri=REDIRECT_URI,
        scope=SCOPE,
        key="google_login",
        extras_params={"prompt": "consent", "access_type": "offline"},
        use_container_width=True,
    )

    if result and "token" in result:
        st.session_state.token = result["token"]
        st.rerun()

else:
    token = st.session_state.token["access_token"]

    # Fetch user info
    user_info = requests.get(
        "https://www.googleapis.com/oauth2/v3/userinfo",
        headers={"Authorization": f"Bearer {token}"}
    ).json()

    st.success(f"Logged in as {user_info.get('email')}")
    st.write(f"**Name:** {user_info.get('name')}")
    st.write(f"**Email:** {user_info.get('email')}")
    if user_info.get("picture"):
        st.image(user_info["picture"], width=80)

    if st.button("Logout"):
        st.session_state.token = None
        st.rerun()