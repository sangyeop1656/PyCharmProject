from urllib.parse import urlparse

result = urlparse('https://section.blog.naver.com/BlogHome.naver?directoryNo=0&currentPage=1&groupId=0')
print (result)
print(result.geturl())
print(result.fragment)