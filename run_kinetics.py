#!/usr/bin/env python3
"""
Reaction Kinetics Explorer — Root Launcher
Runs the local HTTP server from the kinetics_app directory and launches your browser.
"""

import os
import sys
import webbrowser
import socket
from http.server import HTTPServer, SimpleHTTPRequestHandler

def find_available_port(start_port=8000, max_port=8050):
    for port in range(start_port, max_port):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(('127.0.0.1', port)) != 0:
                return port
    return start_port

def main():
    root_dir = os.path.dirname(os.path.abspath(__file__))
    app_dir = os.path.join(root_dir, 'kinetics_app')
    
    if os.path.isdir(app_dir):
        os.chdir(app_dir)
    else:
        os.chdir(root_dir)

    port = find_available_port(8000)
    server_address = ('127.0.0.1', port)
    url = f"http://localhost:{port}/index.html"

    print("=" * 70)
    print("  REACTION KINETICS EXPLORER -- Local Server Starting")
    print("=" * 70)
    print(f"  Application URL: {url}")
    print("  Opening your web browser...")
    print("  Press Ctrl+C to terminate.")
    print("=" * 70)

    try:
        webbrowser.open(url)
    except Exception as e:
        print(f"Please open your browser manually and visit: {url}")

    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server... Done.")
        httpd.server_close()
        sys.exit(0)

if __name__ == '__main__':
    main()
