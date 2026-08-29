"""RateLimit Lab - Interactive API Rate-Limiting Visualizer.

Step 1: a minimal Flask backend. No rate limiting is applied yet -
every request is allowed. Limiting strategies arrive in a later step.
"""

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    """Root endpoint: simple JSON response confirming the API is running."""
    return jsonify(
        {
            "service": "RateLimit Lab",
            "status": "success",
            "message": "RateLimit Lab is running.",
        }
    )


@app.route("/api/test")
def api_test():
    """Test endpoint. Currently allows every request (rate limiting comes later)."""
    return jsonify({"status": "success", "message": "API request received"})


@app.route("/api/health")
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    # debug=True gives auto-reload and detailed errors during development.
    app.run(host="0.0.0.0", port=5000, debug=True)