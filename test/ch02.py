from urllib.request import urlopen

f = urlopen('https://www.google.co.kr/?client=safari&channel=mac_bm')

#print(f.read(500).decode('utf-8'))

html =f.read().decode('utf-8')
print(html[:500])