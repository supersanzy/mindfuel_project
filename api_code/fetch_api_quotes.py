import requests


def fetch_quotes(url):
    """Accepts the URL as a parameter, fetches the quotes and returns it"""
    try: 
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as err:
        print(f"HTTP Error: {err}")
    except requests.exceptions.RequestException as err:
        print(f"Request failed: {err}")
    except requests.exceptions.Timeout:
        print("The server took too long to respond")

# response = fetch_quotes(url)
