from urllib.request import urlopen
from html.parser import HTMLParser

class ImageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.result = []

    def handle_starttag(self, tag, attrs):
        if tag != 'img':
            return
        for name, value in attrs:
            if name == 'src':
                self.result.append(value)
def parse_image(data):
    parser = ImageParser()
    parser.feed(data)
    dataset = set(x for x in parser.result)
    return dataset

def main():
    url = 'https://www.google.com/'

    with urlopen(url) as f :
        charset = f.headers.get_param('charset')
        data = f.read().decode(charset)

    dataset = parse_image(data)
    print(">>>>>>>>>Fetch Images from", url)
    print("\n".join(sorted(dataset)))

if __name__== '__main__':

    main()