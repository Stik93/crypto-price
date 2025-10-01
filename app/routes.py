from flask import Blueprint, jsonify
import requests

main = Blueprint("main", __name__)

@main.route("/price/<coin>")
def get_price(coin):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd"
    response = requests.get(url)
    if response.status_code != 200:
        return jsonify({"error": "Unable to fetch data"}), 500
    return jsonify(response.json())
