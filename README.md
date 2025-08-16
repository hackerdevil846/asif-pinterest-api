# Pinterest API

A Flask-based REST API for searching and downloading images from Pinterest. This API provides endpoints to search for images and includes a beautiful web interface for easy testing.

## Features

- 🔍 **Search Pinterest Images**: Search for images using keywords
- 📥 **Download Images**: Download images from Pinterest URLs
- 🌐 **Web Interface**: Beautiful, responsive web interface for testing
- 🚀 **Easy Deployment**: Ready for deployment on various platforms
- 📱 **Mobile Responsive**: Works perfectly on desktop and mobile devices

## API Endpoints

### 1. Search Images
```
GET /api/pinterest/search?query=<search_term>&count=<number>
```

**Parameters:**
- `query` (required): Search term (e.g., "beautiful sunset")
- `count` (optional): Number of images to return (1-10, default: 5)

**Example:**
```bash
curl "http://localhost:5000/api/pinterest/search?query=beautiful%20sunset&count=5"
```

**Response:**
```json
{
  "success": true,
  "query": "beautiful sunset",
  "count": 5,
  "results": [
    "https://i.pinimg.com/564x/...",
    "https://i.pinimg.com/564x/..."
  ],
  "timestamp": "2024-01-01T12:00:00"
}
```

### 2. Download Images
```
POST /api/pinterest/download
```

**Request Body:**
```json
{
  "urls": [
    "https://i.pinimg.com/564x/...",
    "https://i.pinimg.com/564x/..."
  ]
}
```

**Response:**
```json
{
  "success": true,
  "downloaded_count": 2,
  "images": [
    {
      "filename": "pinterest_image_1_abc123.jpg",
      "size": 45678,
      "original_url": "https://i.pinimg.com/564x/..."
    }
  ]
}
```

### 3. Health Check
```
GET /api/pinterest/health
```

**Response:**
```json
{
  "status": "healthy",
  "service": "Pinterest API",
  "timestamp": "2024-01-01T12:00:00",
  "endpoints": {
    "search": "/api/pinterest/search?query=<search_term>&count=<number>",
    "download": "/api/pinterest/download (POST with URLs)",
    "health": "/api/pinterest/health"
  }
}
```

## Installation & Setup

### Prerequisites
- Python 3.11+
- pip

### Local Development

1. **Clone or download this repository**
   ```bash
   git clone <your-repo-url>
   cd pinterest-api
   ```

2. **Create and activate virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python src/main.py
   ```

5. **Access the application**
   - Web Interface: http://localhost:5000
   - API Base URL: http://localhost:5000/api/pinterest

## Deployment

### Option 1: Deploy to Heroku

1. **Create a Procfile**
   ```
   web: python src/main.py
   ```

2. **Deploy to Heroku**
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

### Option 2: Deploy to Railway

1. **Connect your GitHub repository to Railway**
2. **Railway will automatically detect the Python app and deploy**

### Option 3: Deploy to Render

1. **Connect your GitHub repository to Render**
2. **Set the build command**: `pip install -r requirements.txt`
3. **Set the start command**: `python src/main.py`

### Option 4: Deploy to DigitalOcean App Platform

1. **Connect your GitHub repository**
2. **Configure the app settings**:
   - Build Command: `pip install -r requirements.txt`
   - Run Command: `python src/main.py`

## Project Structure

```
pinterest-api/
├── src/
│   ├── models/
│   │   └── user.py          # Database models
│   ├── routes/
│   │   ├── user.py          # User API routes
│   │   └── pinterest.py     # Pinterest API routes
│   ├── static/
│   │   └── index.html       # Web interface
│   ├── database/
│   │   └── app.db          # SQLite database
│   └── main.py             # Flask application entry point
├── venv/                   # Virtual environment
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Environment Variables

For production deployment, you may want to set these environment variables:

- `FLASK_ENV`: Set to `production` for production deployment
- `SECRET_KEY`: Set a secure secret key for Flask sessions
- `PORT`: Port number (default: 5000)

## Usage Examples

### Using curl

**Search for images:**
```bash
curl -X GET "http://localhost:5000/api/pinterest/search?query=nature&count=3"
```

**Download images:**
```bash
curl -X POST "http://localhost:5000/api/pinterest/download" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://i.pinimg.com/564x/example.jpg"]}'
```

### Using Python requests

```python
import requests

# Search for images
response = requests.get(
    "http://localhost:5000/api/pinterest/search",
    params={"query": "beautiful landscape", "count": 5}
)
data = response.json()
print(f"Found {data['count']} images")

# Download images
download_response = requests.post(
    "http://localhost:5000/api/pinterest/download",
    json={"urls": data["results"][:2]}
)
download_data = download_response.json()
print(f"Downloaded {download_data['downloaded_count']} images")
```

### Using JavaScript (Frontend)

```javascript
// Search for images
async function searchImages(query, count = 5) {
    const response = await fetch(
        `/api/pinterest/search?query=${encodeURIComponent(query)}&count=${count}`
    );
    return await response.json();
}

// Download images
async function downloadImages(urls) {
    const response = await fetch('/api/pinterest/download', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ urls })
    });
    return await response.json();
}
```

## Error Handling

The API returns appropriate HTTP status codes and error messages:

- `400 Bad Request`: Invalid parameters or missing required fields
- `404 Not Found`: No images found for the search query
- `500 Internal Server Error`: Server-side errors
- `503 Service Unavailable`: External API unavailable
- `504 Gateway Timeout`: Request timeout

Example error response:
```json
{
  "error": "Query parameter is required",
  "usage": "/api/pinterest/search?query=beautiful sunset&count=5"
}
```

## Rate Limiting & Best Practices

- The API limits image count to 10 per request to prevent abuse
- Use reasonable delays between requests to avoid overwhelming the Pinterest API
- Cache results when possible to reduce API calls
- Handle errors gracefully in your applications

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions:

1. Check the API health endpoint: `/api/pinterest/health`
2. Review the error messages in the API responses
3. Check the server logs for detailed error information
4. Ensure all dependencies are properly installed

## Changelog

### v1.0.0
- Initial release
- Pinterest image search functionality
- Image download capability
- Web interface for testing
- Complete API documentation
- Ready for deployment

