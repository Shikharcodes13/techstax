# Quick Start Checklist

## What You Need to Do Manually

### 1. MongoDB Setup (Choose One)

**Option A: MongoDB Atlas (Easiest - Cloud)**
- [ ] Sign up at [mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas)
- [ ] Create free cluster
- [ ] Create database user (save username/password)
- [ ] Whitelist IP (allow from anywhere for testing)
- [ ] Copy connection string

**Option B: Local MongoDB**
- [ ] Install MongoDB locally
- [ ] Start MongoDB service
- [ ] Connection string: `mongodb://localhost:27017/`

### 2. Backend Configuration

- [ ] Go to `webhook-repo/` folder
- [ ] Copy `.env.example` to `.env`
- [ ] Edit `.env` and paste your MongoDB connection string:
  ```env
  MONGODB_URI=your-mongodb-connection-string-here
  ```
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Test: `python app.py` (should run on port 5000)

### 3. Expose Backend to Internet (for GitHub)

- [ ] Download ngrok from [ngrok.com](https://ngrok.com/download)
- [ ] Start backend: `python app.py` (keep running)
- [ ] In new terminal: `ngrok http 5000`
- [ ] Copy the HTTPS URL (e.g., `https://abc123.ngrok.io`)

### 4. GitHub Webhook Setup

- [ ] Go to your GitHub repo → Settings → Webhooks → Add webhook
- [ ] Payload URL: `https://your-ngrok-url.ngrok.io/webhook`
- [ ] Content type: `application/json`
- [ ] Events: Select "Pushes" and "Pull requests"
- [ ] Click "Add webhook"

### 5. Frontend Setup

- [ ] Go to `ui/` folder
- [ ] Install: `npm install`
- [ ] (Optional) Create `.env` with: `REACT_APP_API_URL=http://localhost:5000`
- [ ] Start: `npm start`

### 6. Test It!

- [ ] Push to your GitHub repo
- [ ] Check backend terminal for logs
- [ ] Check UI at `http://localhost:3000` (updates every 15 seconds)

---

## Summary: 3 Main Manual Steps

1. **MongoDB**: Get connection string (Atlas or local)
2. **Backend**: Add MongoDB URI to `.env` file
3. **GitHub**: Add webhook URL (from ngrok) to your repo

Everything else is automated! 🚀
