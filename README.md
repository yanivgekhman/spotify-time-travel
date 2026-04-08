# 🎵 Billboard to Spotify: Time-Travel Playlist Generator

An automated Python application that travels back in time to scrape the Billboard Hot 100 chart for any historical date, and instantly compiles it into a private Spotify playlist using the Spotify Web API.

## ✨ Features

* **Historical Web Scraping:** Dynamically extracts chart data (Artists and Song Titles) from Billboard's website using `BeautifulSoup4`.
* **Spotify API Integration:** Communicates seamlessly with the Spotify Web API via `Spotipy` to search for specific tracks and manage user playlists.
* **Secure OAuth 2.0 Authentication:** Implements a full OAuth flow to securely authenticate users without exposing sensitive credentials.
* **Robust Input Validation:** Utilizes Python's `datetime` module to ensure flawless user input and prevent calendar logic errors.
* **Modular Architecture:** Designed with separation of concerns (Scraping, API integration, and User Input) for high readability and easy maintenance.

## 🛠️ Tech Stack

* **Language:** Python
* **Libraries:** * `requests` & `beautifulsoup4` (Web Scraping)
  * `spotipy` (Spotify API Wrapper)
  * `python-dotenv` (Environment Variable Management)

## ⚙️ Setup and Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yanivgekhman/spotify-time-travel.git](https://github.com/yanivgekhman/spotify-time-travel.git)
   cd spotify-time-travel
2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
3. Set up Spotify Developer Credentials:
Go to the Spotify Developer Dashboard.
Create a new application to get your `Client ID` and `Client Secret`.
Set your Redirect URI in the dashboard settings to `http://127.0.0.1:3000/callback`.
4. Configure Environment Variables:
Create a file named .env in the root directory.
Add your credentials to the .env file exactly like this (no spaces around the '='):
```bash
CLIENT_ID=your_client_id_here
CLIENT_SECRET=your_client_secret_here
redirect_uri=[http://127.0.0.1:3000/callback](http://127.0.0.1:3000/callback)
```
## 🚀 Usage
Run the main script from your terminal:

```bash
python main.py
```
You will be prompted to enter a date in the `YYYY-MM-DD` format (e.g., 2018-07-28).
The script will scrape the top 100 songs for that date, search for them on Spotify, and automatically create a new private playlist in your library!

## 👨‍💻 Author
**Yaniv Gekhman**

LinkedIn: [linkedin.com/in/yanivgeh](linkedin.com/in/yanivgeh)