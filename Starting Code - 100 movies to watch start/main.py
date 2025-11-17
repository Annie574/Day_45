import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"
FILE = 'movies.txt'

# Write your code below this line 👇

response = requests.get(URL)

soup = BeautifulSoup(response.text, "html.parser")

titles = [title.getText().encode('latin1', errors='replace').decode('utf-8', errors='replace') for title in soup.find_all(name="h3", class_="title")]

titles.reverse()

with open(FILE, "w") as file:
    for title in titles:
        file.write(f"{title}\n")

print("Completed!")