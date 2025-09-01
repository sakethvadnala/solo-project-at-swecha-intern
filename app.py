import streamlit as st
import json
import random
#to send otp ..........
import http.client

conn = http.client.HTTPSConnection("api.corpus.swecha.org")

payload = "{\n  \"phone_number\": \"9347981852\"\n}"

headers = { 'content-type': "application/json" }

conn.request("POST", "/api/v1/auth/login/send-otp", payload, headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
#to verify otp....
import http.client

conn = http.client.HTTPSConnection("api.corpus.swecha.org")

payload = "{\n  \"phone_number\": \"9347981852\",\n  \"otp_code\": \"623399\"\n}"

headers = { 'content-type': "application/json" }

conn.request("POST", "/api/v1/auth/login/verify-otp", payload, headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
# Page config
st.set_page_config(page_title="🎶 Music Mood Recommender", page_icon="🎵", layout="centered")

# Title
st.title("🎶 Music Mood Recommender")
st.write("Select your mood and I’ll recommend songs that match it!")

# Load songs dataset
with open("songs.json", "r") as f:
    songs = json.load(f)

# Mood options
moods = list(songs.keys())
selected_mood = st.selectbox("How are you feeling today?", moods)

if selected_mood:
    st.subheader(f"Here are some {selected_mood} songs for you 🎧")
    recs = random.sample(songs[selected_mood], min(3, len(songs[selected_mood])))

    for track in recs:
        st.markdown(f"🎵 **{track['title']}** by *{track['artist']}*")
        if track.get("link"):
            st.markdown(f"[▶️ Listen here]({track['link']})")


