class document
 init (url, title)
 int id autoincrement
 string Url
 int score 



class searchengine
   list<document> documents

   init()
    for item in  json. load():
      documents.add(Document(url : item.url, ))