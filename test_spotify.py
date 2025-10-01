import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv

# carica variabili da .env
load_dotenv()

# setup client credentials
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=os.getenv("SPOTIFY_CLIENT_ID"),
    client_secret=os.getenv("SPOTIFY_CLIENT_SECRET")
))

# playlist della challenge
playlist_id = "01f0rC7j8WYif2pZP6XQ7j"
results = sp.playlist_tracks(playlist_id)

print("🎵 Tracce trovate:")
for item in results['items']:
    track = item['track']
    print(f"- {track['name']} - {track['artists'][0]['name']} (ISRC: {track['external_ids'].get('isrc')})")
