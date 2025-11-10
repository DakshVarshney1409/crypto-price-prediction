import requests
import json

#alpha-vantage key
api_key = 'K9B5C91NLC3ZWYJW'

url = f'https://www.alphavantage.co/query?function=DIGITAL_CURRENCY_DAILY&symbol=BTC&market=EUR&apikey={api_key}'
r = requests.get(url, verify=False)
data = r.json()

with open('data_daily.json', 'w') as json_file:
    json.dump(data, json_file)
