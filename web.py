import streamlit as st

st.set_page_config(layout="wide")

# -------------------------
# Custom Spotify Styling
# -------------------------
st.markdown("""
<style>
body {
    background-color: #121212;
}
.stApp {
    background-color: #121212;
    color: white;
}

/* Top Navbar */
.navbar {
    background-color: black;
    padding: 15px 25px;
    font-size: 18px;
    font-weight: bold;
}

/* Sidebar */
.sidebar {
    background-color: #000000;
    padding: 20px;
    height: 100vh;
}

/* Cards */
.spotify-card {
    background-color: #181818;
    padding: 15px;
    border-radius: 10px;
    transition: 0.3s;
}
.spotify-card:hover {
    background-color: #282828;
    transform: scale(1.03);
}
.song-title {
    font-weight: bold;
    margin-top: 10px;
}
.song-artist {
    font-size: 14px;
    color: #b3b3b3;
}

/* Buttons */
.stButton>button {
    background-color: #1DB954;
    color: white;
    border-radius: 30px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# Top Navbar
# -------------------------
st.markdown('<div class="navbar">🎧 Spotify</div>', unsafe_allow_html=True)

# -------------------------
# Layout Columns
# -------------------------
col1, col2 = st.columns([1, 4])

# -------------------------
# Sidebar
# -------------------------
with col1:
    st.markdown('<div class="sidebar">', unsafe_allow_html=True)
    st.subheader("Your Library")
    st.write("• Playlists")
    st.write("• Podcasts")
    st.write("• Liked Songs")
    st.markdown("---")
    st.button("➕ Create Playlist")
    st.markdown('</div>', unsafe_allow_html=True)

# -------------------------
# Main Content
# -------------------------
with col2:
    st.markdown("## Trending Songs")

    # Grid Layout
    row1 = st.columns(5)

    songs = [
        ("Aaya Sher", "Anirudh Ravichander"),
        ("Bairi", "Virat, Heena"),
        ("GO", "BLACKPINK"),
        ("Ek Din", "Arijit Singh"),
        ("Bairan", "Banjaare")
    ]

    for col, song in zip(row1, songs):
        with col:
            st.markdown('<div class="spotify-card">', unsafe_allow_html=True)
            st.image("https://via.placeholder.com/200x200.png?text=Album", use_column_width=True)
            st.markdown(f'<div class="song-title">{song[0]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="song-artist">{song[1]}</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("### 🎯 Skill-Based Audio Journeys")

    if st.button("Start English Learning Journey"):
        st.success("Launching your structured audio journey 🎧")