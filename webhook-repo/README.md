# GitHub Webhook Listener - Checkpoint 1

Flask backend application that receives GitHub webhook events and stores them in MongoDB.

## Features

- Receives GitHub webhook events (PUSH, PULL_REQUEST, MERGE)
- Parses and stores only required fields in MongoDB
- Exposes GET /events API endpoint
- Comprehensive logging and validation
- Unit tests included

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your MongoDB URI and other settings
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

   The server will start on `http://0.0.0.0:5000`

## API Endpoints

### POST /webhook
Receives GitHub webhook events.

**Headers:**
- `X-GitHub-Event`: Event type (push, pull_request)
- `Content-Type`: application/json

**Supported Events:**
- `push`: Detected as PUSH action
- `pull_request`: Detected as PULL_REQUEST or MERGE (if merged=true)

**Response:**
- `200 OK`: Event stored successfully
- `400 Bad Request`: Invalid payload or unsupported event
- `500 Internal Server Error`: Database error

### GET /events
Retrieves latest events from MongoDB.

**Query Parameters:**
- `limit` (optional): Maximum number of events (default: 10, max: 100)

**Response:**
```json
[
  {
    "author": "Travis",
    "action": "PUSH",
    "from_branch": null,
    "to_branch": "staging",
    "timestamp": "2021-04-01T21:30:00Z"
  }
]
```

### GET /health
Health check endpoint.

## Testing

Run unit tests:
```bash
python -m pytest tests/
```

Or using unittest:
```bash
python -m unittest discover tests
```

## Manual Testing with GitHub

1. **Expose local server using ngrok:**
   ```bash
   ngrok http 5000
   ```

2. **Add webhook to your GitHub repository:**
   - Go to Settings → Webhooks → Add webhook
   - Payload URL: `https://your-ngrok-url.ngrok.io/webhook`
   - Content type: `application/json`
   - Events: Select `push` and `pull_request`
   - Add webhook

3. **Trigger events:**
   - Push to a branch
   - Create a pull request
   - Merge a pull request

4. **Verify:**
   - Check logs for successful event processing
   - Query GET /events to see stored events
   - Check MongoDB collection for stored documents

## Project Structure

```
webhook-repo/
├── app.py              # Flask application entry point
├── config.py           # Configuration management
├── models.py           # Event model
├── routes.py           # API routes and webhook handlers
├── services.py         # MongoDB service
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
├── README.md           # This file
└── tests/              # Unit tests
    ├── __init__.py
    ├── test_routes.py
    └── test_services.py
```

## Data Schema

Events stored in MongoDB collection `events`:

```json
{
  "_id": "ObjectId",
  "request_id": "string",
  "author": "string",
  "action": "PUSH | PULL_REQUEST | MERGE",
  "from_branch": "string | null",
  "to_branch": "string",
  "timestamp": "UTC datetime string"
}
```
