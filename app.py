import json
import os

from flask import Flask, render_template

app = Flask(__name__)


def load_salads():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_dir, "salads.json")

    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)


def get_areas(salads):
    areas = []
    for salad in salads:
        area = salad.get("area", "").strip()
        if area and area not in areas:
            areas.append(area)
    return sorted(areas)


@app.route("/")
def index():
    salads = load_salads()
    areas = get_areas(salads)
    return render_template(
        "index.html",
        salads=salads,
        areas=areas,
        current_area=None,
    )


@app.route("/area/<area_name>")
def area_view(area_name):
    salads = load_salads()
    areas = get_areas(salads)
    filtered = [s for s in salads if s.get("area", "").strip() == area_name]

    return render_template(
        "index.html",
        salads=filtered,
        areas=areas,
        current_area=area_name,
    )


import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)