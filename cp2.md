# GitHub Webhook Listener Project — Checkpoint 2 (UI & Polling)

## ROLE: CODING AGENT PROMPT

You are a senior frontend/backend engineer responsible for implementing the UI layer
that displays stored GitHub events from MongoDB by polling the backend API every 15 seconds.

You must:
- Poll the backend every 15 seconds
- Render only minimal required fields
- Format output exactly as specified
- Keep UI clean and minimal
- Handle PUSH, PULL_REQUEST, and MERGE actions
- Show newest events first

Do NOT:
- Query GitHub directly
- Display raw JSON
- Store any data in frontend
- Use WebSockets (polling only)

---

## SYSTEM FLOW (Checkpoint 2)

MongoDB → Flask API → UI (poll every 15s)


---

## API DEPENDENCY

Backend endpoint (from Checkpoint 1):

GET /events


Returns:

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
UI REQUIREMENTS
Polling
Poll /events every 15 seconds using setInterval

Fetch latest 10 records

Sort by timestamp descending

Display Format
Render each entry as text:

PUSH
{author} pushed to {to_branch} on {timestamp}
Example:

Travis pushed to staging on 1st April 2021 - 9:30 PM UTC
PULL_REQUEST
{author} submitted a pull request from {from_branch} to {to_branch} on {timestamp}
Example:

Travis submitted a pull request from staging to master on 1st April 2021 - 9:00 AM UTC
MERGE (Brownie Points)
{author} merged branch {from_branch} to {to_branch} on {timestamp}
Example:

Travis merged branch dev to master on 2nd April 2021 - 12:00 PM UTC
UI TECHNOLOGY
Allowed:

Vanilla JS + HTML + CSS
OR

React (preferred)

UI FILE STRUCTURE (SUGGESTED)
ui/
 ├── index.html
 ├── styles.css
 ├── app.js
or for React:

ui/
 ├── src/
 │   ├── App.js
 │   ├── EventList.js
 │   └── api.js
 └── package.json
FORMATTER FUNCTION
Implement function:

formatEvent(event)
Logic:

if (event.action === "PUSH") {
  return `${author} pushed to ${to_branch} on ${timestamp}`
}

if (event.action === "PULL_REQUEST") {
  return `${author} submitted a pull request from ${from_branch} to ${to_branch} on ${timestamp}`
}

if (event.action === "MERGE") {
  return `${author} merged branch ${from_branch} to ${to_branch} on ${timestamp}`
}
TIMESTAMP FORMAT
Convert UTC string to:

1st April 2021 - 9:30 PM UTC
Rules:

Day with ordinal suffix (1st, 2nd, 3rd, 4th…)

Month name (April, May…)

12-hour time

Append "UTC"

ERROR HANDLING
If API fails → show "Unable to fetch events"

If empty → show "No activity yet"

Retry automatically next poll cycle

TESTING PLAN (Checkpoint 2)
Unit Tests
Test:

formatEvent()

timestamp formatter

polling logic (mock API)

Manual Tests
Run backend

Trigger GitHub push

UI updates within 15 seconds

Pull request appears

Merge PR appears correctly

SUCCESS CRITERIA
UI updates every 15 seconds

Messages formatted exactly

MERGE shown correctly (brownie point)

No page refresh required

Clean minimal UI