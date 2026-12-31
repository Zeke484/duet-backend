import os
import json
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler, HTTPServer

API_KEY = os.environ.get("GEMINI_API_KEY", "")
API_URL = "https://generativelanguage.googleapis.com/v1beta"

class DuetHandler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_GET(self):

        if self.path == "/models":

            if not API_KEY:
                self.send_json({
                    "status": "error",
                    "message": "Gemini API key is missing."
                }, 503)
                return

            try:
                request = urllib.request.Request(
                    API_URL + "/models?pageSize=100",
                    headers={"x-goog-api-key": API_KEY}
                )

                with urllib.request.urlopen(
                    request, timeout=30
                ) as response:
                    data = json.loads(response.read())

                models = [
                    model["name"]
                    for model in data.get("models", [])
                    if "generateContent" in model.get(
                        "supportedGenerationMethods", []
                    )
                ]

                self.send_json({
                    "app": "Duet",
                    "version": "0.7",
                    "status": "connected",
                    "models": models
                })

            except urllib.error.HTTPError as error:
                self.send_json({
                    "status": "error",
                    "message": "Gemini request failed.",
                    "code": error.code
                }, 502)

            except Exception:
                self.send_json({
                    "status": "error",
                    "message": "Gemini connection unavailable."
                }, 502)

            return

        self.send_json({
            "app": "Duet",
            "version": "0.7",
            "status": "online",
            "message": "Duet backend is ready!"
        })

port = int(os.environ.get("PORT", 10000))
server = HTTPServer(("0.0.0.0", port), DuetHandler)
server.serve_forever()
