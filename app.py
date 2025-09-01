import streamlit as st
import json
import random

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

