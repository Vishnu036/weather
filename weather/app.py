from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

API_KEY = "c34fa0ba8c97d675fa51a85e5c5870a7"  # Replace with your actual key

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/weather", methods=["POST"])
def weather():
    city = request.json["city"]

    # Step 1: Get latitude & longitude
    geo_url = f"https://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={API_KEY}"
    geo = requests.get(geo_url).json()
    print("GEO:", geo)

    # Check if API returned valid data
    if not isinstance(geo, list) or len(geo) == 0:
        return jsonify({"error": "City not found or API key problem"}), 404

    lat = geo[0]["lat"]
    lon = geo[0]["lon"]

    # Step 2: Get weather using lat & lon
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    response = requests.get(weather_url).json()

    data = {
        "city": response["name"],
        "temp": response["main"]["temp"],
        "feels_like": response["main"]["feels_like"],
        "humidity": response["main"]["humidity"],
        "wind": response["wind"]["speed"],
        "description": response["weather"][0]["description"],
        "icon": response["weather"][0]["icon"]
    }

    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
