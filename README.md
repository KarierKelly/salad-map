# Singapore Salad Shops Map

A personal, non-commercial record of light salad shops in Singapore.

This site was built to address a specific gap: food delivery apps such as GrabFood and Foodpanda do not easily let a user filter salad shops by walking distance from their current location. This project is a small personal map and list for that purpose.

## What this site does

- Shows a Leaflet map centred on Singapore
- Displays salad shop markers with shop name, area, address, personal star rating, short English review, and a photo
- Allows filtering by area (e.g. `Paya Lebar`)
- Is intentionally English-only in its current version

## Important disclaimer

This is a personal record of salad shops in Singapore.  
All reviews and ratings are personal opinions, not professional advice.  
This site provides no paid placement, no commercial service, and no transaction of any kind.

## Tech stack

- Python 3
- Flask
- Jinja2 templates
- Leaflet.js + OpenStreetMap tiles
- JSON data file (`salads.json`)
- Static photos in `static/photos/`

## Project structure

```text
SaladMap/
├── app.py
├── salads.json
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── photos/
    └── qrcode.png