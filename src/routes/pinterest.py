from flask import Blueprint, jsonify, request, send_file
import requests
import os
import tempfile
import uuid
from datetime import datetime
import logging

pinterest_bp = Blueprint('pinterest', __name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@pinterest_bp.route('/search', methods=['GET'])
def search_images():
    """
    Search for images on Pinterest
    Query parameters:
    - query: Search term (required)
    - count: Number of images to return (optional, default=5, max=10)
    """
    try:
        # Get query parameters
        query = request.args.get('query', '').strip()
        count = request.args.get('count', '5')
        
        # Validate query
        if not query:
            return jsonify({
                'error': 'Query parameter is required',
                'usage': '/api/pinterest/search?query=beautiful sunset&count=5'
            }), 400
        
        # Validate and limit count
        try:
            count = int(count)
            count = max(1, min(count, 10))  # Limit between 1-10
        except ValueError:
            count = 5
        
        logger.info(f"Searching for '{query}' with count={count}")
        
        # Call Pinterest API
        api_url = 'https://api.easy0.repl.co/v1/pinterest'
        response = requests.get(f"{api_url}?search={query}", timeout=30)
        
        if response.status_code != 200:
            return jsonify({
                'error': 'Failed to fetch images from Pinterest API',
                'status_code': response.status_code
            }), 500
        
        data = response.json()
        
        if not data or 'data' not in data or not data['data']:
            return jsonify({
                'error': f'No images found for "{query}"',
                'query': query,
                'results': []
            }), 404
        
        # Limit results to requested count
        image_urls = data['data'][:count]
        
        return jsonify({
            'success': True,
            'query': query,
            'count': len(image_urls),
            'results': image_urls,
            'timestamp': datetime.now().isoformat()
        })
        
    except requests.exceptions.Timeout:
        return jsonify({
            'error': 'Request timeout while fetching images'
        }), 504
    except requests.exceptions.RequestException as e:
        logger.error(f"Request error: {str(e)}")
        return jsonify({
            'error': 'Failed to connect to Pinterest API'
        }), 503
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({
            'error': 'An unexpected error occurred'
        }), 500

@pinterest_bp.route('/download', methods=['POST'])
def download_images():
    """
    Download images from Pinterest URLs
    Request body:
    {
        "urls": ["url1", "url2", ...],
        "format": "zip" (optional)
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'urls' not in data:
            return jsonify({
                'error': 'URLs array is required in request body',
                'example': {'urls': ['https://example.com/image1.jpg']}
            }), 400
        
        urls = data['urls']
        if not isinstance(urls, list) or len(urls) == 0:
            return jsonify({
                'error': 'URLs must be a non-empty array'
            }), 400
        
        # Limit number of URLs
        urls = urls[:10]
        
        downloaded_images = []
        temp_dir = tempfile.mkdtemp()
        
        for i, url in enumerate(urls):
            try:
                # Download image
                img_response = requests.get(url, timeout=15, stream=True)
                img_response.raise_for_status()
                
                # Generate filename
                file_extension = url.split('.')[-1].split('?')[0]
                if file_extension not in ['jpg', 'jpeg', 'png', 'gif', 'webp']:
                    file_extension = 'jpg'
                
                filename = f"pinterest_image_{i+1}_{uuid.uuid4().hex[:8]}.{file_extension}"
                filepath = os.path.join(temp_dir, filename)
                
                # Save image
                with open(filepath, 'wb') as f:
                    for chunk in img_response.iter_content(chunk_size=8192):
                        f.write(chunk)
                
                downloaded_images.append({
                    'filename': filename,
                    'filepath': filepath,
                    'url': url,
                    'size': os.path.getsize(filepath)
                })
                
            except Exception as e:
                logger.warning(f"Failed to download image {i+1}: {str(e)}")
                continue
        
        if not downloaded_images:
            return jsonify({
                'error': 'Failed to download any images'
            }), 500
        
        # For now, return info about downloaded images
        # In a production environment, you might want to create a zip file
        # and return it as a download
        
        return jsonify({
            'success': True,
            'downloaded_count': len(downloaded_images),
            'images': [{
                'filename': img['filename'],
                'size': img['size'],
                'original_url': img['url']
            } for img in downloaded_images],
            'note': 'Images downloaded to server. In production, implement file serving or zip download.'
        })
        
    except Exception as e:
        logger.error(f"Download error: {str(e)}")
        return jsonify({
            'error': 'An error occurred while downloading images'
        }), 500

@pinterest_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Pinterest API',
        'timestamp': datetime.now().isoformat(),
        'endpoints': {
            'search': '/api/pinterest/search?query=<search_term>&count=<number>',
            'download': '/api/pinterest/download (POST with URLs)',
            'health': '/api/pinterest/health'
        }
    })

