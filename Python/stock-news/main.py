import smtplib
import requests
import os
from dotenv import load_dotenv
load_dotenv()
STOCK_API_KEY = os.getenv("STOCK_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
MY_EMAIL= os.getenv('YOUR_EMAIL')
PASSWORD= os.getenv("PASSWORD")
RECEIVER_EMAIL=os.getenv('RECEIVER_EMAIL')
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
diff_percent=round((difference/float(yesterday_closing_price))*100)
news_params={
    "apiKey":NEWS_API_KEY,
    "qInTitle":COMPANY_NAME
}
if diff_percent > 0.8:
    news_response=requests.get(NEWS_ENDPOINT, params=news_params)
    articles=news_response.json()['articles']
    three_articles=articles[:3]
    formatted_articles=[f"{STOCK_NAME}:{diff_percent}% \n Headline:{articles['Title']}, \nBrief:{articles['description']}" for article in three_articles]
    with smtplib.SMTP('smpt.gmail.com', 587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=PASSWORD)
        for article in formatted_articles:
            connection.sendmail(from_addr=MY_EMAIL, to_addrs=RECEIVER_EMAIL, msg=article)

