import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class CustomAPIHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        print(f"GET request received: {self.path}")
        if self.path == "/me":
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()

            data = [{"id": 1, "name": "kahogi"}]
            self.wfile.write(json.dumps(data).encode())
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")

    def do_POST(self): ...


server = HTTPServer(("localhost", 8040), CustomAPIHandler)
print("Server started on http://localhost:8040")
server.serve_forever()
