from flask import Flask, request, jsonify, redirect, abort
from datetime import datetime
import string
import random
import validators

# Initialize the Flask application
app = Flask(__name__)
url_store = {}
click_counts = {}

def generate_short_code(length=6):
   
    chars = string.ascii_letters + string.digits
    
    short_code = ''.join(random.choice(chars) for _ in range(length))
    
    while short_code in url_store:
        short_code = ''.join(random.choice(chars) for _ in range(length))
        
    return short_code

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    
    data = request.get_json()

    if not data or 'url' not in data:
        return jsonify({"error": "Missing 'url' in request body."}), 400

    long_url = data['url']

    if not validators.url(long_url):
        return jsonify({"error": f"Invalid URL: '{long_url}' is not a valid URL."}), 400

    # Generate a unique short code for the URL.
    short_code = generate_short_code()

    # Store the original URL and the creation timestamp.
    url_store[short_code] = {
        "url": long_url,
        "created_at": datetime.utcnow()
    }

    click_counts[short_code] = 0

    short_url = f"{request.host_url}{short_code}"
    return jsonify({
        "short_code": short_code,
        "short_url": short_url
    }), 201

@app.route('/<short_code>', methods=['GET'])
def redirect_short_url(short_code):
   
    if short_code not in url_store:
        abort(404)

    click_counts[short_code] += 1
    
    original_url = url_store[short_code]['url']
    return redirect(original_url)

@app.route('/api/stats/<short_code>', methods=['GET'])
def stats(short_code):
    
    if short_code not in url_store:
        abort(404)

    # Retrieve the data for the given short code.
    url_data = url_store[short_code]
    clicks = click_counts.get(short_code, 0)
    
    created_at_iso = url_data['created_at'].isoformat() + "Z"

    # Return the statistics in a JSON response.
    return jsonify({
        "url": url_data['url'],
        "clicks": clicks,
        "created_at": created_at_iso
    })

if __name__ == '__main__':
    # Run the Flask development server.
    app.run(debug=True)
