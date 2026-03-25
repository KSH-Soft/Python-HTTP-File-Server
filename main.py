from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import os
from datetime import datetime

PORT = 6969
DIRECTORY = "downloads"

os.chdir(DIRECTORY)

class LoggingHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {format % args}")

    def do_GET(self):
        client_ip = self.client_address[0]
        file_requested = self.path.lstrip("/")
        print(f"[INFO] Client {client_ip} télécharge : {file_requested}")
        super().do_GET()
        
server = ThreadingHTTPServer(("0.0.0.0", PORT), LoggingHandler)

print(f"Serveur lancé sur http://localhost:{PORT}")
server.serve_forever()
