# # class Page

# # class Index
#     string word
#     List<DocumentPosition> DocumentPositions
# # class DocumentPosition
#     int documentId
#     list<int> positions


# [
#     {
#         word : "value",
#         [
#             {
#                 documentId: "value",
#                 positions: [
#                     2,3,5
#                 ]
#             },
#             {
#                             documentId: "value",
#                             positions: [
#                                 2,3,5
#                             ]
#                         }
#         ]
#     }
# ]

class Book:
    def __init__(self):
        print("HI this is class")

    def page(self, title:str, page_no: int):
        self.title = title
        self.page_no = page_no

s1 = Book()

s1.page("aftab weds nancy", 9)

print(s1.title)
print(s1.page_no)