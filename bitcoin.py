
import sys
import requests

if len(sys.argv) == 1:
    sys.exit("Missing command-line argument")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

try:
    n = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

API_KEY = "PASTE_YOUR_API_KEY_HERE"

try:
    response = requests.get(
        f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"
    )
    response.raise_for_status()

    price = float(response.json()["data"]["priceUsd"])

except (requests.RequestException, KeyError, ValueError):
    sys.exit("Could not query the CoinCap API")

total = n * price

print(f"${total:,.4f}")
