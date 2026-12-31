from api_code.fetch_api_quotes import fetch_quotes


url = "https://zenquotes.io/api/quotes"
response = fetch_quotes(url)
# print(response)
def read_quotes():
    """Appends and stores the quotes and the authors in a list variable"""
    quotes = []
    authors = []
    for r in response:
        for key, value in r.items():
            if key == 'q' and key not in quotes:
                quotes.append(value)
            if key == 'a' and key not in authors:
                authors.append(value)
    return quotes, authors

quotes, authors = read_quotes()

for number, (quote, author) in enumerate(zip(quotes, authors), start=1):
    print(f"{number}: Quote: {quote} - Author: {author}")