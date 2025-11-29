#!/usr/bin/env python3
"""Simple local server to serve the static site on http://localhost:8000"""
import http.server, socketserver, os, sys

PORT = 8000
os.chdir(os.path.dirname(__file__) or ".")
Handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving at http://localhost:{PORT} (Ctrl-C to stop)")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("Stopping server...")
