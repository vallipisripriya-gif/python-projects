import requests
from bs4 import BeautifulSoup

def scrape_quotes(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException:
        print("Network problem vachindi. Internet check chesi malli try cheyandi.")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    quotes = []
    for box in soup.find_all("div", class_="quote"):
        text = box.find("span", class_="text").get_text()
        author = box.find("small", class_="author").get_text()
        quotes.append((text, author))
    return quotes

def save(quotes, filename):
    with open(filename, "w", encoding="utf-8") as f:
        for text, author in quotes:
            f.write(f"{text} - {author}\n")

def main():
    quotes = scrape_quotes("https://quotes.toscrape.com")
    for text, author in quotes:
        print(f"{text} - {author}")
    if quotes:
        save(quotes, "quotes.txt")
        print(f"{len(quotes)} quotes, quotes.txt lo save ayyayi.")

main()