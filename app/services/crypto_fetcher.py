import requests

def fetch_crypto_data():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "bitcoin,ethereum",
        "vs_currencies": "usd",
        "include_24hr_vol": "true"
    }

    response = requests.get(url, params=params)
    data = response.json()

    crypto_list = []

    for coin, values in data.items():
        crypto_list.append({
            "symbol": coin.upper(),
            "price": values["usd"],
            "volume": values.get("usd_24h_vol", 0),
            "market_type": "crypto"
        })

    return crypto_list
