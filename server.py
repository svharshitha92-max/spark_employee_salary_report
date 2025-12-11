import http.server
import socketserver
import webbrowser
import os

PORT = 8000

class MyHttpRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = '/salary_report.html'
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

handler_object = MyHttpRequestHandler

with socketserver.TCPServer(("", PORT), handler_object) as httpd:
    print(f"Server started at http://localhost:{PORT}")
    # Open the browser
    webbrowser.open(f'http://localhost:{PORT}')
    # Serve forever
    httpd.serve_forever()