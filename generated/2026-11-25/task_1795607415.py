#!/usr/bin/env python3
from http.server import HTTPServer, SimpleHTTPRequestHandler
import sys

port = 8080
server = HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler)
print(f"Server running on http://0.0.0.0:{port}")
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped")

