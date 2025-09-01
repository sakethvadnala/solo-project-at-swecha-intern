import streamlit as st
import json
import random
import http.client

# --------------------------------------
# API Config
# --------------------------------------
API_HOST = "api.corpus.swecha.org"
SEND_OTP_PATH = "/api/v1/auth/login/send-otp"
VERIFY_OTP_PATH = "/api/v1/auth/login/verify-otp"

# --------------------------------------
# Streamlit Page Config
# --------------------------------------
st.set_page_config(page_title="🎶 Music Mood Recommender", page_icon="🎵", layout="centered")
st.title("🔑 OTP Login + 🎶 Music Mood Recommender")

# Maintain session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "phone" not in st.session_state:
    st.session_state.phone = None

# --------------------------------------
# OTP Login Flow
# --------------------------------------
if not st.session_state.logged_in:
    phone = st.text_input("📱 Enter your phone number", value=st.session_state.phone or "")

    if st.button("Send OTP"):
        if phone:
            try:
                conn = http.client.HTTPSConnection(API_HOST)
                payload = json.dumps({"phone_number": phone})
                headers = {'content-type': "application/json"}
                conn.request("POST", SEND_OTP_PATH, payload, headers)
                res = conn.getresponse()
                data = res.read().decode("utf-8")

                if res.status == 200:
                    st.success("✅ OTP sent successfully!")
                    st.session_state.phone = phone
                else:
                    st.error(f"❌ Failed: {data}")

            except Exception as e:
                st.error(f"⚠️ Error: {str(e)}")

    # OTP input (only shown if phone entered)
    if st.session_state.phone:
        otp = st.text_input("🔢 Enter OTP", type="password")

        if st.button("Verify OTP"):
            try:
                conn = http.client.HTTPSConnection(API_HOST)
                payload = json.dumps({
                    "phone_number": st.session_state.phone,
                    "otp_code": otp
                })
                headers = {'content-type': "application/json"}
                conn.request("POST", VERIFY_OTP_PATH, payload, headers)
                res = conn.getresponse()
                data = res.read().decode("utf-8")

                if res.status == 200:
                    st.success("🎉 Login successful!")
                    st.session_state.logged_in = True
                else:
                    st.error("❌ Invalid OTP or expired.")

            except Exception as e:
                st.error(f"⚠️ Error: {str(e)}")

else:
    # --------------------------------------
    # Music Recommender (after login)
    # --------------------------------------
    st.success(f"Welcome {st.session_state.phone} 🎉")

    st.subheader("🎶 Music Mood Recommender")
    st.write("Select your mood and I’ll recommend songs that match it!")

    # Load songs dataset
    with open("songs.json", "r") as f:
        songs = json.load(f)

    moods = list(songs.keys())
    selected_mood = st.selectbox("How are you feeling today?", moods)

    if selected_mood:
        st.subheader(f"Here are some {selected_mood} songs for you 🎧")
        recs = random.sample(songs[selected_mood], min(3, len(songs[selected_mood])))

        for track in recs:
            st.markdown(f"🎵 **{track['title']}** by *{track['artist']}*")
            if track.get("link"):
                st.markdown(f"[▶️ Listen here]({track['link']})")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.phone = None



