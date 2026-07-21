from flask import Flask, render_template, request, jsonify
from main import fetch_weather_data, display_weather   # your existing functions

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/weather")
def get_weather():
    city = request.args.get("city")
    if not city:
        return jsonify({"error": "city is required"}), 400

    response = fetch_weather_data(city)

    # Handle city-not-found / API errors before parsing
    if response.status_code != 200:
        return jsonify({"error": "location not found"}), 404

    data = display_weather(response)   # now returns a dict, see main.py changes
    data["city"] = city
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)
