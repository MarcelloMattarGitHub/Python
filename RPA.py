from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import re
import sys

def is_valid_url(url):
    """Validate the given URL."""
    regex = re.compile(
        r'^(?:http|https)://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+(?:[A-Z]{2,6}\.?|[A-Z0-9-]{2,}\.?)|'  # Domain
        r'localhost|'  # localhost
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}|'  # OR IP
        r'\[?[A-F0-9]*:[A-F0-9:]+\]?)'  # OR IPv6
        r'(?::\d+)?'  # Optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return re.match(regex, url) is not None

def open_browser_with_url(url):
    """Open Chrome browser and navigate to the URL."""
    try:
        # Set up Chrome options
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")  # Open browser in maximized mode
        
        # Provide the path to ChromeDriver
        service = Service('/path/to/chromedriver')  # Update the path to your ChromeDriver
        driver = webdriver.Chrome(service=service, options=chrome_options)

        # Open the URL
        driver.get(url)
        print(f"Browser opened with URL: {url}")
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

def main():
   # """Main function to handle the RPA console."""
  #  print("=== RPA Console ===")
  #  print("Enter a URL to open it in Chrome. Type 'exit' to quit.")
    
   # while True:
       # url = input("Enter URL: ").strip()
        
       # if url.lower() == 'exit':
           # print("Exiting RPA Console. Goodbye!")
           # break
        
       # if not is_valid_url(url):
          #  print("Invalid URL. Please enter a valid URL starting with 'http://' or 'https://'.")
          #  continue
        
        open_browser_with_url("https://www.google.com.br")

if __name__ == "__main__":
    main()