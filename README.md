# RateLimit Lab - Interactive API Rate-Limiting Visualizer

A small, educational project that shows how API rate limiting works. In the
finished project, requests to a simple Flask API will be throttled with
different rate-limiting strategies (e.g. fixed window, sliding window, token
bucket) and the results will be visualized in a small frontend, making it easy
to see how limits, bursts, and throttled responses behave in real time.

## Current functionality (Step 1)

A minimal Flask backend with three endpoints. No rate limiting is applied yet -
every request is allowed.

| Method | Endpoint      | Description                                         |
| ------ | ------------- | --------------------------------------------------- |
| GET    | `/`           | Simple JSON response confirming the API is running  |
| GET    | `/api/test`   | Test endpoint; currently allows every request       |
| GET    | `/api/health` | Health check                                        |

## Installation

1. Make sure Python 3.8+ is installed (`python --version`).
2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running the server

```bash
python app.py
```

Flask will start at `http://127.0.0.1:5000`. Debug mode is on, so the server
auto-reloads whenever `app.py` changes.

## Testing the endpoints

While the server is running, open a second terminal and run:

```bash
curl http://127.0.0.1:5000/
curl http://127.0.0.1:5000/api/test
curl http://127.0.0.1:5000/api/health
```

Or just open the URLs in a browser. You should see responses like:

```json
{"service": "RateLimit Lab", "status": "success", "message": "RateLimit Lab is running."}
{"status": "success", "message": "API request received"}
{"status": "healthy"}
```