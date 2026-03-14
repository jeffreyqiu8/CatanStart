# Step 1: Import the HTTP server module
from http.server import HTTPServer, BaseHTTPRequestHandler


# Step 2: Create a request handler class
class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # This method handles GET requests
        pass

        # Step 3: Send response status code
        self.send_response(200)  # 200 means "OK"

        # Step 4: Send headers
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        # Step 5: Send the actual content
        message = "<h1>Hello from Python HTTP Server!</h1>"
        self.wfile.write(message.encode())


# Step 6: Configure server settings
HOST = 'localhost'
PORT = 8000


# Step 7: Create and start the server
if __name__ == '__main__':
    server = HTTPServer((HOST, PORT), SimpleHandler)
    print(f"Server running on http://{HOST}:{PORT}")
    server.serve_forever()
