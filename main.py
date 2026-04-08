import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import os
import datetime

load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
redir = os.getenv("REDIRECT_URI")

def get_date():
    current_year = datetime.datetime.now().year

    while True:
        date_str = input("Please enter a date (YYYY-MM-DD): ")

        try:
            valid_date = datetime.datetime.strptime(date_str, "%Y-%m-%d")

            if 1958 <= valid_date.year <= current_year:
                return date_str
            else:
                print(f"Year must be between 1958 and {current_year}.")

        except ValueError:
            print("Invalid date or format. Please use YYYY-MM-DD.")

def scrape_billboard(date):
    header = {
        "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                     "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
    }
    response = requests.get(f"https://www.billboard.com/charts/hot-100/{date}",headers=header)
    response.raise_for_status()

    soup = BeautifulSoup(response.text,"html.parser")
    results = soup.find_all("div", class_="o-chart-results-list-row-container")

    song_list = []
    for result in results:
        song_name = result.find('h3').getText().strip()
        artist_tag = result.find('h3').find_next_sibling('span')
        artist_name = artist_tag.getText().strip() if artist_tag else "Unknown"
        song_list.append((artist_name, song_name))

    return song_list

def create_spotify_playlist(song_list, date):
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID,
                                                   client_secret=CLIENT_SECRET,
                                                   redirect_uri=redir,
                                                   scope='playlist-modify-private'))

    spo_response = sp.current_user()
    user_id = spo_response['id']

    track_ids = []

    error_counter = 0
    for item in song_list:
        try:
            spotify_result = sp.search(q=f"{item[1]} {item[0]}", limit=1, type="track")
            track_ids.append(spotify_result['tracks']['items'][0]['id'])
        except IndexError:
            print(f"{error_counter+1}. \"{item[0]} - {item[1]}\" couldn't be found on Spotify.")
            error_counter+=1


    new_playlist = sp.user_playlist_create(user=user_id,name=f"{date} Billboard 100",public=False,description="python playlists ;)")
    sp.playlist_add_items(new_playlist['id'],track_ids)

    print(f"Playlist created successfully! #{error_counter} error(s) occurred during track search.")

if __name__ == "__main__":
    date = get_date()
    songs = scrape_billboard(date)
    create_spotify_playlist(songs, date)
