import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from datetime import datetime
import os

PORT = int(os.environ.get('PORT', 3000))

class LocationHandler(BaseHTTPRequestHandler):
    
    def _set_headers(self, status=200, content_type='application/json'):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def do_OPTIONS(self):
        self._set_headers()
    
    def do_GET(self):
        parsed_path = urlparse(self.path)
        
        # Serve index.html at root path
        if parsed_path.path == '/' or parsed_path.path == '/index.html':
            try:
                with open('index.html', 'r', encoding='utf-8') as f:
                    content = f.read()
                self._set_headers(content_type='text/html')
                self.wfile.write(content.encode())
            except FileNotFoundError:
                self._set_headers(404)
                response = {'error': 'index.html not found'}
                self.wfile.write(json.dumps(response).encode())
            return
        
        # Health check endpoint
        if parsed_path.path == '/health':
            self._set_headers()
            response = {
                'status': 'healthy',
                'timestamp': datetime.now().isoformat()
            }
            self.wfile.write(json.dumps(response).encode())
            return
        
        # Location endpoint
        if parsed_path.path == '/location':
            query_params = parse_qs(parsed_path.query)
            
            # Get coordinates from query parameters
            lat = query_params.get('lat', [None])[0] or query_params.get('latitude', [None])[0]
            lon = query_params.get('lon', [None])[0] or query_params.get('longitude', [None])[0]
            
            if lat and lon:
                self._set_headers()
                response = {
                    'coordinates': {
                        'latitude': float(lat),
                        'longitude': float(lon)
                    },
                    'timestamp': datetime.now().isoformat()
                }
                self.wfile.write(json.dumps(response).encode())
            else:
                self._set_headers(400)
                response = {
                    'error': 'Missing coordinates',
                    'message': 'Please provide latitude and longitude as query parameters (e.g., ?lat=40.7128&lon=-74.0060)'
                }
                self.wfile.write(json.dumps(response).encode())
            return
        
        # 404 for other paths
        self._set_headers(404)
        response = {'error': 'Not found'}
        self.wfile.write(json.dumps(response).encode())
    
    def do_POST(self):
        if self.path == '/location':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            
            try:
                data = json.loads(body.decode())
                lat = data.get('lat') or data.get('latitude')
                lon = data.get('lon') or data.get('longitude')
                
                if lat and lon:
                    self._set_headers()
                    response = {
                        'received': True,
                        'coordinates': {
                            'latitude': float(lat),
                            'longitude': float(lon)
                        },
                        'timestamp': datetime.now().isoformat()
                    }
                    self.wfile.write(json.dumps(response).encode())
                else:
                    self._set_headers(400)
                    response = {
                        'error': 'Missing coordinates',
                        'message': 'Please provide latitude and longitude in the request body'
                    }
                    self.wfile.write(json.dumps(response).encode())
            except json.JSONDecodeError:
                self._set_headers(400)
                response = {'error': 'Invalid JSON'}
                self.wfile.write(json.dumps(response).encode())
            return
        
        self._set_headers(404)
        response = {'error': 'Not found'}
        self.wfile.write(json.dumps(response).encode())
    
    def log_message(self, format, *args):
        # Custom log format
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {args[0]}")

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', PORT), LocationHandler)
    print(f'Location service running on port {PORT}')
    print(f'Health check: http://localhost:{PORT}/health')
    print(f'Location endpoint: http://localhost:{PORT}/location')
    print('Press Ctrl+C to stop')
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nShutting down server...')
        server.shutdown()
