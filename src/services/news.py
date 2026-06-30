import requests
from config import Config


class NewsService:

    @staticmethod
    def get_news():

        url = (
          "https://newsapi.org/v2/everything"
          "?q=India"
          "&sortBy=publishedAt"
          "&language=en"
          f"&apiKey={Config.NEWS_API_KEY}"
        )

        response = requests.get(url)

        if data.get("status") != "ok":
            print(data)
            return f"News API error: {data.get('message', 'Unknown error')}"

        data = response.json()

        print(data)

        articles = data.get("articles", [])[:5]
        
        if not articles:
            return "I couldn't find any news headlines right now."

        headlines = []
        
        for i, article in enumerate(articles, start=1):
            headlines.append(f"Headline {i}. {article['title']}.")
        
        result = "Here are today's top headlines. " + " ".join(headlines)
        print(result)
        return result
