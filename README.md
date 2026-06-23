# Band Promo & Audience Analytics Platform

A lightweight Flask web application built for a student cover band to promote upcoming performances, collect audience interest, and summarize engagement data.

## Features

- Landing page with band introduction, performance timeline, setlist, and contact links
- Audience interest form for collecting song preferences and referral sources
- SQLite database for storing form submissions
- Analytics dashboard showing total responses, most anticipated songs, and audience discovery channels
- Custom HTML/CSS styling for a music-focused promotional page

## Tech Stack

- Python
- Flask
- SQLite
- HTML
- CSS

## Example Use Case

This project was designed for a real student cover band promotion workflow. It helps collect audience feedback before performances and summarizes engagement patterns for future event planning.

## How to Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py

Then open:
http://127.0.0.1:5000/

Analytics page:

http://127.0.0.1:5000/analytics