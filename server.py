"""
Factory Machine + Dashboard Server
Machine: http://localhost:9000
Dashboard: http://localhost:5000

Run: python server.py
Or double-click: start.bat
"""

import http.server
import json
import os
import sys
import threading
import time
from urllib.parse import urlparse

# Shared sensor data
sensor_data = {
    "running": False,
    "power": 0,
    "temperature": 20.0,
    "pressure": 101.0,
    "speed": 0,
    "vibration": 0.0,
    "anomalies": [],
    "timestamp": ""
}

data_lock = threading.Lock()


class MachineHandler(http.server.SimpleHTTPRequestHandler):
    """Handler for machine simulator (port 9000)"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.dirname(os.path.abspath(__file__)), **kwargs)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        super().end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == '/api/sensors':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            with data_lock:
                self.wfile.write(json.dumps(sensor_data).encode())
            return

        if parsed.path == '/' or parsed.path == '/index.html':
            self.path = '/machine-simulator.html'

        super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == '/api/sensors':
            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length)
            try:
                new_data = json.loads(body)
                with data_lock:
                    sensor_data.update(new_data)
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(b'{"ok":true}')
                print(f"[POST] power={new_data.get('power')} temp={new_data.get('temperature')} speed={new_data.get('speed')}")
            except:
                self.send_response(400)
                self.end_headers()
            return

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def log_message(self, format, *args):
        pass  # Suppress logs


class DashboardHandler(http.server.SimpleHTTPRequestHandler):
    """Handler for dashboard (port 5000)"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.dirname(os.path.abspath(__file__)), **kwargs)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        super().end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == '/api/sensors':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            with data_lock:
                out = json.dumps(sensor_data).encode()
                self.wfile.write(out)
            print(f"[GET] power={sensor_data.get('power')} running={sensor_data.get('running')}")
            return

        if parsed.path == '/' or parsed.path == '/index.html':
            self.path = '/dashboard.html'

        super().do_GET()

    def log_message(self, format, *args):
        pass


class ReuseAddrServer(http.server.HTTPServer):
    allow_reuse_address = True
    allow_reuse_port = True


def start_server(handler, port, name):
    server = ReuseAddrServer(('127.0.0.1', port), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    print(f"  {name}: http://localhost:{port}")
    return server


def main():
    print()
    print("=" * 50)
    print("  FACTORY MACHINE + DASHBOARD SERVER")
    print("=" * 50)
    print()

    s1 = start_server(MachineHandler, 9000, "Machine Simulator ")
    s2 = start_server(DashboardHandler, 5000, "Dashboard        ")

    print()
    print("  Open in browser:")
    print("    Machine:   http://localhost:9000")
    print("    Dashboard: http://localhost:5000")
    print()
    print("  Press Ctrl+C to stop")
    print("=" * 50)
    print()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down...")
        s1.shutdown()
        s2.shutdown()
        print("Done.")


if __name__ == '__main__':
    main()
