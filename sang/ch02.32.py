from wsgiref.simple_server import make_server
def my_app(environ, start_response):
        status = '200 OK'
        headers = [('Content-type', 'text/plain')]
        start_response(status, headers)

        reponse = [b'This is a sample WSGI application!']
        return reponse

if __name__ == '__main__':
        print("Started WSGI Server on port 8888...")
        server = make_server('', 8888, my_app)
        server.serve_forever()

from django.http import HTTPResponse, HttpResponse
import datetime

def current_time(request):
    now = datetime.datetime.now()
    html = "<html><body><h1>%s</h1></body></html>" % now
    return HttpResponse(html)