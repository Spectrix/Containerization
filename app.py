from http.server import BaseHTTPRequestHandler, HTTPServer
import os
import socket

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        hostname = socket.gethostname()
        pid = os.getpid()
        html = f"""
        <h1>Proyek 6 - Containerization dengan Docker</h1>
        <p><b>Hostname / Container ID:</b> {hostname}</p>
        <p><b>Process ID (PID):</b> {pid}</p>
        """
        self.wfile.write(html.encode("utf-8"))

if __name__ == "__main__":
    PORT = 8000
    print(f"Server berjalan di port {PORT}...")
    HTTPServer(("0.0.0.0", PORT), SimpleHandler).serve_forever()
