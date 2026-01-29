# GitHub Webhook Listener Project — Execution Plan

## ROLE: CODING AGENT PROMPT

You are a senior full-stack engineer responsible for implementing a system that:
1. Receives GitHub webhook events (PUSH, PULL_REQUEST, MERGE)
2. Stores only required fields in MongoDB
3. Exposes an API to read latest events
4. Builds a polling UI (every 15 seconds) to show formatted messages

You must:
- Follow schema strictly
- Minimize stored data
- Produce clean, testable code
- Implement Checkpoint 1 only unless instructed otherwise
- Add logging and validation
- Write basic tests

Do NOT:
- Overfetch GitHub payload
- Store full webhook payload
- Skip verification steps

---

## SYSTEM ARCHITECTURE

GitHub Repo (action-repo)
│
▼
Webhook (Flask API - webhook-repo)
│
▼
MongoDB
│
▼
UI (polls every 15s)


---

## DATA SCHEMA (MongoDB)

Collection: `events`

```json
{
  "_id": "ObjectId",
  "request_id": "string",
  "author": "string",
  "action": "PUSH | PULL_REQUEST | MERGE",
  "from_branch": "string",
  "to_branch": "string",
  "timestamp": "UTC datetime string"
}

CHECKPOINT 1 — CORE BACKEND PIPELINE

GOAL
Webhook receiver works end-to-end:

GitHub → Flask → MongoDB → API

(No UI in this checkpoint)

TASK BREAKDOWN
1. Create webhook-repo (Flask API)
Directory structure:

webhook-repo/
 ├── app.py
 ├── requirements.txt
 ├── config.py
 ├── models.py
 ├── routes.py
 ├── services.py
 └── tests/
2. Webhook Endpoint
Endpoint:

POST /webhook
Responsibilities:

Detect event type via GitHub headers

Support:

push

pull_request

merge (PR merged == true)

Parse only minimal required fields

3. Payload Parsing Rules
PUSH event
author = payload["pusher"]["name"]
from_branch = null
to_branch = payload["ref"] (strip "refs/heads/")
request_id = payload["after"] (commit hash)
action = "PUSH"
PULL_REQUEST event
author = payload["pull_request"]["user"]["login"]
from_branch = payload["pull_request"]["head"]["ref"]
to_branch = payload["pull_request"]["base"]["ref"]
request_id = payload["pull_request"]["id"]
action = "PULL_REQUEST"
MERGE event
Same as pull_request event, but only if:

payload["pull_request"]["merged"] == true
Then:

action = "MERGE"
4. MongoDB Service
Implement functions:

insert_event(event_dict)
get_latest_events(limit=10)
Constraints:

Use pymongo

MongoDB URI via environment variable

Insert only schema fields

5. Validation Layer
Reject request if:

Missing required fields

Unsupported event type

Invalid JSON payload

Return:

200 OK → stored
400 Bad Request → rejected
TESTING PLAN (Checkpoint 1)
Unit Tests
Write tests for:

push payload parsing

pull_request payload parsing

merge payload parsing

MongoDB insert function

Mock:

MongoDB client

Flask request object

Manual Testing
Steps:

Run Flask server locally

Expose using ngrok

Add webhook to GitHub repo:

push

pull_request

Verify MongoDB receives documents

SUCCESS CRITERIA
Webhook endpoint receives GitHub events

Correct action type detected

MongoDB stores formatted data

No extra payload stored

Logs show successful writes

LOGGING
Log the following:

event type

author

branch info

DB insert success/failure

SECURITY (MINIMAL)
Reject non-JSON requests

Optional: GitHub signature validation

OUTPUT FORMAT (API PREP FOR UI)
Endpoint:

GET /events
Response:

[
  {
    "author": "Travis",
    "action": "PUSH",
    "from_branch": null,
    "to_branch": "staging",
    "timestamp": "2021-04-01T21:30:00Z"
  }
]
EXECUTION ORDER
Build Flask server

Add webhook endpoint

Implement payload parser

Connect MongoDB

Insert records

Write tests

Perform manual webhook test

NEXT CHECKPOINT (NOT IMPLEMENTED)
Checkpoint 2 will include:

UI polling MongoDB every 15 seconds

Display formatted messages:

{author} pushed to {to_branch} on {timestamp}

{author} submitted pull request from {from_branch} to {to_branch}

{author} merged branch {from_branch} to {to_branch}


