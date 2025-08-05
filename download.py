#!/usr/bin/env python3
# Python Script: HTTP Client for downloading webpage content
import urllib.request
import urllib.error

# Define the URL to fetch data from
URL = 'https://www.python.org'

def fetch_data(url):
    try:
        # Open the URL and fetch content
        response = urllib.request.urlopen(url)
        data = response.read()  # Read raw HTML data
        content = data.decode('utf-8')  # Decode bytes to string (UTF-8)
        return content
    except urllib.error.HTTPError as e:
        return f"HTTP Error: {e.code} - {e.reason}"
    except urllib.error.URLError as e:
        return f"URL Error: {e.reason}"
    except Exception as e:
        return f"Unexpected Error: {str(e)}"

if __name__ == "__main__":
    print(f"Fetching data from {URL}...\n")
    webpage_content = fetch_data(URL)
    print(webpage_content)
