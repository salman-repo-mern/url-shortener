from flask import Flask, request, jsonify, redirect, abort
from datetime import datetime
import string
import random
import validators

app = Flask(__name__)

# In-memory storage
url_store = {}       # Stores short_code -> original URL and timestamp
click_counts = {}    # Tracks how many times each short link was used

def generate_short_code(length=6):
    """Generate a random alphanumeric short code."""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    """Endpoint to create a short URL from a long one."""
    data = request.get_json()
    
    if not data or 'url' not in data:
        return jsonify({"error": "Missing URL"}), 400

    long_url = data['url']

    if not validators.url(long_url):
        return jsonify({"error": "Invalid URL"}), 400

    # Generate a unique short code
    short_code = generate_short_code()
    while short_code in url_store:
        short_code = generate_short_code()

    # Store the mapping
    url_store[short_code] = {
        "url": long_url,
        "created_at": datetime.utcnow()
    }
    click_counts[short_code] = 0

    return jsonify({
        "short_code": short_code,
        "short_url": request.host_url + short_code
    }), 201

@app.route('/<short_code>', methods=['GET'])
def redirect_short_url(short_code):
    """Redirect from short URL to the original long URL."""
    if short_code not in url_store:
        abort(404)

    click_counts[short_code] += 1
    return redirect(url_store[short_code]['url'])

@app.route('/api/stats/<short_code>', methods=['GET'])
def stats(short_code):
    """Returns statistics for a given short URL."""
    if short_code not in url_store:
        abort(404)

    data = url_store[short_code]
    return jsonify({
        "url": data['url'],
        "clicks": click_counts[short_code],
        "created_at": data['created_at'].isoformat() + "Z"
    })

if __name__ == '__main__':
    app.run(debug=True)
