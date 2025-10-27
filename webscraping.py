from bs4 import BeautifulSoup
import requests

url = "http://findjesusgodinho.com/"
page = requests.get(url)

soup = BeautifulSoup(page.content, "html.parser")

# Extracting all info from a class
# results = soup.find_all('div', class_='hobbies-and-experience')
# for result in results:
#     print(result.text)

# Extracting specific blocks of info through ids
# results = soup.find(id = 'projects')
# print(results.text)

# Extracting info using element type and string
# results = soup.find_all('h1',string=lambda text:"about me" in text.lower())
# for result in results:
#     print(result.text)

# Grabbing attributes of elements using the element against the attribute
# results = soup.find_all('div', class_="contact-me")
# for result in results:
#     hyperlink = result.find('a')['href']
#     print(f"found the following links   : {hyperlink} \n")
