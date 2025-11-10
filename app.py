from flask import Flask, render_template, jsonify, request
import requests

app = Flask(__name__)

ACCESS_TOKEN = "test"
BASE_URL = "https://www.microburbs.com.au/report_generator/api/suburb"

# Frontend route
@app.route("/")
def index():
    return render_template("index.html")

# Proxy to get suburbs
@app.route("/api/suburbs")
def get_suburbs():
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}", "Content-Type": "application/json"}
    response = requests.get(f"{BASE_URL}/suburbs", headers=headers)
    return jsonify(response.json())

# Proxy to get demographics
@app.route("/api/demographics")
def get_demographics():
    suburb = request.args.get("suburb")
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}", "Content-Type": "application/json"}
    response = requests.get(f"{BASE_URL}/demographics", headers=headers, params={"suburb": suburb})
    return jsonify(response.json())

# Proxy to get properties for sale
@app.route("/api/properties")
def get_properties():
    suburb = request.args.get("suburb")
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}", "Content-Type": "application/json"}
    url = f"{BASE_URL}/properties?suburb={suburb}"
    try:
        resp = requests.get(url, headers=headers)
        resp.raise_for_status()
        return jsonify(resp.json())
    except requests.exceptions.HTTPError as e:
        return jsonify({"error": str(e), "details": resp.text}), resp.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
