# Location Service

A simple Python microservice that returns user location coordinates when pinged.

## Setup

Just Python 3.6+

## Running the Service

```bash
python server.py
```

The service will start on port 3000 by default. You can change the port:

```bash
PORT=8080 python server.py
```

### Health Check
```
GET /health
```

Response:
```json
{
  "status": "healthy",
  "timestamp": "2025-11-27T12:00:00.000000"
}
```

### Get Location (GET)
```
GET /location?lat=40.7128&lon=-74.0060
```

Response:
```json
{
  "coordinates": {
    "latitude": 40.7128,
    "longitude": -74.006
  },
  "timestamp": "2025-11-27T12:00:00.000000"
}
```

### Post Location (POST)
```
POST /location
Content-Type: application/json

{
  "lat": 40.7128,
  "lon": -74.0060
}
```

Response:
```json
{
  "received": true,
  "coordinates": {
    "latitude": 40.7128,
    "longitude": -74.006
  },
  "timestamp": "2025-11-27T12:00:00.000000"
}
```

## Usage

### Web Interface (Recommended)

1. Start the location service:
   ```bash
   python server.py
   ```

2. Open your browser and go to: **http://localhost:3000**

3. Click "Get My Location" - your browser will ask for permission to access your location

4. The service will automatically detect and display your coordinates

### API Testing

Using curl:
```bash
# Health check
curl http://localhost:3000/health

# GET request
curl "http://localhost:3000/location?lat=40.7128&lon=-74.0060"

# POST request
curl -X POST http://localhost:3000/location \
  -H "Content-Type: application/json" \
  -d '{"lat": 40.7128, "lon": -74.0060}'
```

## How It Works

The web interface uses the browser's Geolocation API to automatically get the user's device location (with their permission), then sends those coordinates to the Python service which validates and returns them with a timestamp.
