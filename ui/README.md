# GitHub Webhook Events UI

React application that displays GitHub webhook events by polling the backend API every 15 seconds.

## Features

- Polls `/events` endpoint every 15 seconds
- Displays formatted event messages
- Supports PUSH, PULL_REQUEST, and MERGE events
- Clean, minimal UI
- Automatic error handling and retry

## Setup

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Configure API URL (optional):**
   Create a `.env` file in the `ui` directory:
   ```
   REACT_APP_API_URL=http://localhost:5000
   ```
   If not set, defaults to `http://localhost:5000`

3. **Start the development server:**
   ```bash
   npm start
   ```

   The app will open at `http://localhost:3000`

## Build for Production

```bash
npm run build
```

This creates an optimized production build in the `build` folder.

## Event Formatting

Events are displayed in the following format:

- **PUSH**: `{author} pushed to {to_branch} on {timestamp}`
- **PULL_REQUEST**: `{author} submitted a pull request from {from_branch} to {to_branch} on {timestamp}`
- **MERGE**: `{author} merged branch {from_branch} to {to_branch} on {timestamp}`

Timestamps are formatted as: `1st April 2021 - 9:30 PM UTC`

## Project Structure

```
ui/
├── public/
│   └── index.html
├── src/
│   ├── App.js          # Main app component
│   ├── App.css         # App styles
│   ├── EventList.js    # Event list component with polling
│   ├── EventList.css   # Event list styles
│   ├── api.js          # API service
│   ├── utils.js        # Formatting utilities
│   ├── index.js        # React entry point
│   └── index.css       # Global styles
├── package.json
└── README.md
```

## Testing

Run tests:
```bash
npm test
```

## Requirements

- Node.js 14+ and npm
- Backend API running on the configured URL (default: http://localhost:5000)
