import requests
import json
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse, urlunparse
from urllib.robotparser import RobotFileParser
from collections import deque


def normalize_url(url):
     check = urlparse(url)
     check = check._replace(fragment = '', path = check.path.rstrip("/"))
     return urlunparse(check)

def robot_parse(url):
     check = urlparse(url)
     domain = check.netloc
     if domain not in robot_cache:
          rp = RobotFileParser()
          rp.set_url(f'https://{domain}/robots.txt')
          rp.read()
          robot_cache[domain] = rp

     else:
          rp = robot_cache[domain]
     return rp

count = 0
robot_cache = {}
frontier = deque(['https://www.python.org'])
visited = set()
max_crawl = 100
temp_store = []
while frontier and len(temp_store) < max_crawl:
    
    url = frontier.popleft()
    rp = robot_parse(url)
    if not rp.can_fetch('*',url):
        continue

    if url in visited:
        continue
    else:
        try:
             response = requests.get(url, timeout=5)
             response.raise_for_status()
             final_url = normalize_url(response.url)

             if final_url in visited:
                  continue
             visited.add(final_url)

        except requests.exceptions.HTTPError as http_err:
              continue
        except requests.exceptions.ConnectionError:
             continue
        except requests.exceptions.Timeout:
             continue
		
                  
        soup = BeautifulSoup(response.text, 'html.parser')
        links = soup.find_all('a', href=True)
        page_title = soup.title.get_text(strip=True) if soup.title else "no title"
        page_text = soup.get_text(separator=" ",strip=True)
        temp_store.append({"url": final_url,
						   "page title": page_title,
						   "page text": page_text
		})
		
        for i in links:
                lin = i['href']
                full_url = urljoin(url, lin)
                full_url = normalize_url(full_url)
                check = urlparse(full_url)
                if check.scheme in ('http','https'):
                    if check.netloc =='www.python.org':
                        if full_url in frontier or full_url in visited:
                            continue
                        else:
                            frontier.append(full_url)
                            count+=1
                        print(full_url)
                    else:
                         continue
                else:
                    continue			

# content_map = {}

# for doc in temp_store:
#     content = doc["page text"]
#     if content not in content_map:
#         content_map[content] = []
#     content_map[content].append(doc["url"])

# for urls in content_map.values():
#     if len(urls) > 1:
#         print("Duplicate content:")
#         for url in urls:
#             print(url)
#         print()

with open("docu.json", "w", encoding="utf-8") as f:
    json.dump(temp_store, f , indent=4, ensure_ascii=False)