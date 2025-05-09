from http.server import HTTPServer, SimpleHTTPRequestHandler

class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200, 'ok')
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b'<h1>Hello, world!</h1><hr>')
        super().do_GET()

if __name__ == '__main__':
    server = HTTPServer(('localhost', 8888), MyHandler)
    print("Started httpserver on port 8888...")
    print("press Ctrl-C to quit Web server.")
    server.serve_forever()