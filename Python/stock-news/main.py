import requests
import os
from dotenv import load_dotenv
load_dotenv()
STOCK_API_KEY = os.getenv("STOCK_API_KEY")
SECRET_KEY = os.getenv("SECRET_KEY")
STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"
STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
stock_params={
    "function":"TIME_SERIES_DAILY",
    "symbol":STOCK_NAME,
    "apikey":STOCK_API_KEY
}
response=requests.get(STOCK_ENDPOINT,params=stock_params)
data=response.json()["Time Series (Daily)"]
data_list=[value for(key,value) in data.items()]
yesterday=data_list[0]
yesterday_closing_price=yesterday['4. close']
day_before_yesterday=data_list[1]
day_before_yesterday_closing_price=day_before_yesterday['4. close']
difference=abs(float(yesterday_closing_price)-float(day_before_yesterday_closing_price))
diff_percent=(difference/float(yesterday_closing_price))*100
if diff_percent > 0.8:
    print("AYEE")

