# URL Shortener Service

This project is a simple URL shortening service built with **Flask**. It provides endpoints to shorten a long URL, redirect to the original URL from a short code, and retrieve statistics for a given short link.

---

## 🚀 Getting Started

Follow these steps to set up and run the application on your local machine.

### ✅ Prerequisites

- Python 3.8+

### 🛠️ Setup

1. **Clone or download** this repository.
2. Navigate to the project directory.
3. Install required dependencies:

```bash
pip install Flask validators
Run the application:
```
python app.py
###
Once running, the API will be available at: http://localhost:5000

### 📌 API Endpoints
1. Shorten URL
Endpoint: POST /api/shorten

Description: Creates a short URL for a given long URL.

Request Body:
 {
  "url": "https://www.example.com/very/long/url"
}
Success Response:
Status: 201 Created

{
  "short_code": "abc123",
  "short_url": "http://localhost:5000/abc123"
}
Error Response:
Status: 400 Bad Request – if the URL is missing or invalid.

### 2. Redirect to Original URL
Endpoint: GET /<short_code>

Description: Redirects to the original URL and increments the click count.

Response:
Status: 302 Found – Redirect to original URL.

Error Response:
Status: 404 Not Found – if the short code does not exist.

### 3. Get URL Statistics
Endpoint: GET /api/stats/<short_code>

Description: Retrieves statistics for a specific short URL.

Success Response:
{
  "url": "https://www.example.com/very/long/url",
  "clicks": 5,
  "created_at": "2024-01-01T10:00:00Z"
}
Error Response:
Status: 404 Not Found – if the short code does not exist.

### 🧠 Implementation Details
1. In-Memory Storage:
Uses Python dictionaries (url_store, click_counts) to store data without needing an external database.

2. Short Code Generation:
Random 6-character alphanumeric codes are generated and checked for uniqueness.

3. URL Validation:
The validators library ensures submitted URLs are valid.

4. Concurrency:
Current in-memory solution is suitable for a single-process server. For production, a thread-safe store or database is recommended.

5. Error Handling:
Returns appropriate status codes and error messages for invalid inputs and missing resources.

