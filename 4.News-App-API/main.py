import requests
query = input("what news do you want to search for? ")
api = "8ba36aa2e7d24957bfe09660071f807b"
url = f"https://newsapi.org/v2/everything?q=tesla&from=2025-10-21&sortBy=publishedAt&apiKey=8ba36aa2e7d24957bfe09660071f807b"
print(url)
c = requests.get(url)
data = c.json()
articles = data["articles"]
for index, article in enumerate(articles): #enumerate is used to get the index of the articles:
    print(index + 1, ".", article["title"], article["url"])
    print("\n****************************************\n")