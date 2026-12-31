
import os
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class DuetHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        response = {
            "app": "Duet",
            "version": "0.6",
            "status": "online",
            "message": "Duet backend is ready!"
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())

port = int(os.environ.get("PORT", 10000))
server = HTTPServer(("0.0.0.0", port), DuetHandler)
server.serve_forever()
