import requests
from bs4 import BeautifulSoup
import csv

def scrape_quotes(url):
    # Send a GET request to the website
    response = requests.get(url)
    
    # Check if the request was successful
    if response.status_code != 200:
        print(f"Failed to retrieve the page. Status code: {response.status_code}")
        return []

    # Parse the HTML content using BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Find all the quote blocks on the page
    quotes_data = soup.find_all('div', class_='quote')
    
    scraped_quotes = []
    
    # Extract text and author for each quote
    for quote in quotes_data:
        text = quote.find('span', class_='text').text
        author = quote.find('small', class_='author').text
        scraped_quotes.append({'Quote': text, 'Author': author})
        
    return scraped_quotes

def save_to_csv(data, filename):
    # Save the scraped data into a CSV file
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=['Quote', 'Author'])
        writer.writeheader()
        for row in data:
            writer.writerow(row)
    print(f"Successfully saved {len(data)} quotes to '{filename}'.")

if __name__ == "__main__":
    print("=== Web Scraper Started ===")
    
    # Using a safe-to-scrape sandbox website
    target_url = "http://quotes.toscrape.com/"
    
    print(f"Scraping data from: {target_url}")
    quotes = scrape_quotes(target_url)
    
    if quotes:
        save_to_csv(quotes, 'quotes_data.csv')
    else:
        print("No data found to save.")
