from urllib.parse import urlparse, urlunparse
from urllib.robotparser import RobotFileParser
from collections import Counter
# def normalize_url(url):

#     check = urlparse(url)
#     check = check._replace(fragment = '')
#     return urlunparse(check)



# fullurl = 'https://www.python.org/jobs/?page=1#top'


# new_url = normalize_url(fullurl)

# print(new_url)

# robots_cache = {}
# url = 'https://www.python.org/about/'

# def robot_parse(url):
#     check = urlparse(url)
#     domain = check.netloc

#     if domain not in robots_cache:
#             rp = RobotFileParser()
#             rp.set_url(f'https://{domain}/robots.txt')
#             rp.read()
#             robots_cache[domain] = rp

#     else:
#             rp = robots_cache[domain]

#     return rp

# word_counts = Counter(["the", "cat", "sat", "on", "the", "mat", "the", "cat"])

# Top 2 most frequent words
# print(word_counts.most_common(2))
# # Output: [('the', 3), ('cat', 2)]

# # All words sorted by count
# print(word_counts.most_common())

# words = ["python", "is", "fun", "python", "programming"]

# for pos, word in enumerate(words):
#     print(pos, word)

url = 'https://www.python.org/about/apps/'
# check = urlparse(url)
# check = check._replace(fragment = '')
# check = check.path.rstrip("/")
# print(check)

test_url = input("enter: ")


if test_url.startswith('"') and test_url.endswith('"'):
    print(test_url)
    without = test_url.strip('"')
    print(without) 