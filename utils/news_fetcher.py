import requests
from config import NEWS_API_KEY

def fetch_news():
    url = f"https://serpapi.com/search.json?q=AI+news&tbm=nws&num=10&api_key={NEWS_API_KEY}"
    
    response = requests.get(url)
    data = response.json()

    news_list = []

    if "news_results" in data:
        for news in data["news_results"]:
            news_list.append({
                "title": news.get("title"),
                "link": news.get("link"),
                "snippet": news.get("snippet")
            })

    return news_list