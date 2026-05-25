# 🎞️ Retro Cinema Booking App

A cinema ticket booking web app built with **Streamlit**, designed to give movie lovers an immersive retro theatre experience — right from their browser.

Built by **Group 7, SC12** as part of the Computational Thinking and Design Course:
- Shrish Regmi(1010441)
- Ethan Lucas (1010102)
- Brendan Low (1006550)

---

## 🎬 About

Instead of re-watching classics at home, Retro Cinema gives audiences an in-theatre experience for nostalgic, timeless films. The app lets users browse now-showing movies, filter by genre and release year, and book tickets for multiple attendees — complete with a downloadable receipt.

---

## ✨ Features

- 🔎 **Search & Filter** — search by title, director, or genre; filter by release year
- 🗂️ **Sort** — alphabetically, by tickets left, or by latest release
- 🎟️ **Ticket Booking** — book multiple tickets with per-person pricing and name entry
- 🧒 **Age-based pricing** — $8 for children (under 18), $12 for adults
- 🏷️ **Director's Night discounts** — 30% off all Christopher Nolan films on the last Friday of every month
- 📄 **Downloadable receipt** — generates a text receipt after each booking
- 🖼️ **Movie posters** — displayed in a 4-column grid and on each movie's detail page

---

## 🗂️ Project Structure

```
retro-cinema-booking/
├── retro_cinema_booking.ipynb                     # Main Colab notebook (setup + app code)
├── movie_library.py                               # Movie data & helper functions
├── assets/                                        # Movie poster images (M001.jpg – M025.jpg)
└── README.md
```

---

## 🚀 How to Run (Google Colab)

This app is designed to run on **Google Colab** with **ngrok** for public access.

### 1. Open the notebook in Google Colab

Upload `retro_cinema_booking.ipynb` to [colab.research.google.com](https://colab.research.google.com) and open it.

### 2. Set up your ngrok token

Sign up at [ngrok.com](https://ngrok.com) and get your free auth token. In the first cell, replace the placeholder:

```python
!ngrok authtoken YOUR_NGROK_TOKEN_HERE
```

> ⚠️ Never share or commit your real ngrok token publicly.

### 3. Upload movie posters

Upload your `assets/` folder to Google Drive under `My Drive/CTDPics/`. Posters should be named `M001.jpg` through `M025.jpg`.

### 4. Run all cells

Run all cells in order. The last cell will output a public ngrok URL — open it in your browser to use the app.

---

## 🎟️ Pricing

| Viewer | Base Price |
|--------|-----------|
| Adult (18+) | $12.00 |
| Child (<18) | $8.00 |

| Director | Discount |
|----------|----------|
| Christopher Nolan | 30% off |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Streamlit | Web app UI |
| pyngrok | Expose Colab app publicly |
| Google Colab | Cloud runtime |
| Google Drive | Poster image storage |

---

## 📽️ Movies in the Lineup

25 classic and modern films including Inception, The Dark Knight, The Godfather, Pulp Fiction, The Matrix, Forrest Gump, Goodfellas, and more.

---

## 📁 Assets

Movie posters were sourced from IMDB. Director's Night promotional posters were generated with Perplexity AI.
