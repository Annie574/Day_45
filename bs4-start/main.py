from bs4 import BeautifulSoup
import requests


response = requests.get("https://news.ycombinator.com/")
yc_web_page = response.text


soup = BeautifulSoup(yc_web_page, "html.parser")
article_tag = soup.find_all(class_="titleline")
article_text = [article.a.getText() for article in article_tag]
article_link = [article.a.get("href") for article in article_tag]
article_upvotes = [int(score.getText().split()[0]) for score in soup.find_all(name="span", class_="score")]

index = article_upvotes.index(max(article_upvotes))

print(article_text[index], article_link[index], article_upvotes[index])




# FILE = "website.html"
#
# with open(FILE) as fp:
#     soup = BeautifulSoup(fp, "html.parser")
#
# with open(FILE) as fp:
    # contents =file.read()
# soup = BeautifulSoup(contents, "html.parser")
# print(contents)
#
# print(soup.title)  # >> <title>Angela's Personal Site</title>
# print(soup.title.name)  # >> title
# print(soup.title.string)  # >> Angela's Personal Site
#
# print(soup.a)  # >> <a href="https://www.appbrewery.co/">The App Brewery</a>
#
# print(soup.li)  # >> <li>The Complete iOS App Development Bootcamp</li>
#
# all_anchor_tags = soup.find_all(name="a")
# print(all_anchor_tags)  # >> [<a href="https://www.appbrewery.co/">The App Brewery</a>, <a href="https://angelabauer.github.io/cv/hobbies.html">My Hobbies</a>, <a href="https://angelabauer.github.io/cv/contact-me.html">Contact Me</a>]
#
# for tag in all_anchor_tags:
#     # print(tag.getText())
#     print(tag.get("href"))
#
# heading = soup.find(name="h1", id="name")
# print(heading)
#
# section_heading = soup.find(name="h3", class_="heading")
# print(section_heading.getText())
# print(section_heading.get("class"))  # >> ['heading']
#
# company_url = soup.select_one(selector="p a")
# print(company_url)  # >> <a href="https://www.appbrewery.co/">The App Brewery</a>
#
# print(soup.select(selector=".heading"))  # >> [<h3 class="heading">Books and Teaching</h3>, <h3 class="heading">Other Pages</h3>]
# print(soup.select(selector="#name"))  # >> [<h1 id="name">Angela Yu</h1>]