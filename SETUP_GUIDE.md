# Complete Setup Guide

This guide walks you through all the manual steps needed to get the GitHub Webhook Listener up and running.

## Prerequisites

1. **Python 3.8+** installed
2. **Node.js 14+** and npm installed
3. **MongoDB** - Either:
   - Local MongoDB installation, OR
   - MongoDB Atlas account (free tier available)
4. **GitHub repository** to connect webhooks to
5. **ngrok** (for exposing local server to GitHub) - [Download here](https://ngrok.com/)

---

## Step 1: Set Up MongoDB

### Option A: MongoDB Atlas (Cloud - Recommended for Testing)

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Sign up for a free account
3. Create a new cluster (free tier M0)
4. Create a database user:
   - Go to "Database Access" → "Add New Database User"
   - Choose "Password" authentication
   - Save the username and password
5. Whitelist your IP:
   - Go to "Network Access" → "Add IP Address"
   - Click "Allow Access from Anywhere" (for testing) or add your IP
6. Get your connection string:
   - Go to "Database" → "Connect" → "Connect your application"
   - Copy the connection string (looks like: `mongodb+srv://username:password@cluster.mongodb.net/`)
   - Replace `<password>` with your actual password
   - Add database name: `mongodb+srv://username:password@cluster.mongodb.net/github_webhooks?retryWrites=true&w=majority`

### Option B: Local MongoDB

1. Install MongoDB locally ([Download](https://www.mongodb.com/try/download/community))
2. Start MongoDB service
3. Connection string will be: `mongodb://localhost:27017/`

---

## Step 2: Configure Backend

1. **Navigate to backend directory:**
   ```bash
   cd webhook-repo
   ```

2. **Create `.env` file:**
   ```bash
   # Copy the example file
   copy .env.example .env
   # On Linux/Mac: cp .env.example .env
   ```

3. **Edit `.env` file** with your MongoDB connection:
   ```env
   # For MongoDB Atlas:
   MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/github_webhooks?retryWrites=true&w=majority
   
   # OR for local MongoDB:
   MONGODB_URI=mongodb://localhost:27017/
   
   DATABASE_NAME=github_webhooks
   COLLECTION_NAME=events
   SECRET_KEY=your-secret-key-here-change-this
   GITHUB_WEBHOOK_SECRET=
   ```

4. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Test the backend:**
   ```bash
   python app.py
   ```
   
   You should see:
   ```
   * Running on http://0.0.0.0:5000
   ```
   
   Press `Ctrl+C` to stop it.

---

## Step 3: Expose Backend to Internet (for GitHub Webhooks)

GitHub needs a public URL to send webhooks. Use ngrok:

1. **Install ngrok:**
   - Download from [ngrok.com](https://ngrok.com/download)
   - Extract and add to PATH, or use full path

2. **Start your backend:**
   ```bash
   cd webhook-repo
   python app.py
   ```
   Keep this running in one terminal.

3. **In a new terminal, start ngrok:**
   ```bash
   ngrok http 5000
   ```
   
   You'll see output like:
   ```
   Forwarding  https://abc123.ngrok.io -> http://localhost:5000
   ```

4. **Copy the HTTPS URL** (e.g., `https://abc123.ngrok.io`)
   - This is your public webhook URL
   - **Important:** This URL changes every time you restart ngrok (unless you have a paid account)

---

## Step 4: Configure GitHub Webhook

1. **Go to your GitHub repository:**
   - Navigate to: `Settings` → `Webhooks` → `Add webhook`

2. **Fill in webhook settings:**
   - **Payload URL:** `https://your-ngrok-url.ngrok.io/webhook`
     - Replace with your actual ngrok URL
   - **Content type:** `application/json`
   - **Secret:** (Leave empty for now, or set a secret and add it to `.env`)
   - **Which events:** Select:
     - ✅ `Just the push event.`
     - ✅ `Let me select individual events.`
       - Check: `Pushes`
       - Check: `Pull requests`

3. **Click "Add webhook"**

4. **Test the webhook:**
   - GitHub will send a test ping
   - Check the webhook delivery logs in GitHub
   - Check your backend terminal for logs
   - You should see: `Received GitHub event: ping` (this is normal)

---

## Step 5: Set Up Frontend

1. **Navigate to UI directory:**
   ```bash
   cd ui
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Configure API URL (Optional):**
   - Create `.env` file in `ui/` directory:
   ```env
   REACT_APP_API_URL=http://localhost:5000
   ```
   - If backend is on a different URL, update this
   - Default is `http://localhost:5000` if not set

4. **Start the frontend:**
   ```bash
   npm start
   ```
   
   Browser should open to `http://localhost:3000`

---

## Step 6: Test the Complete System

### Test PUSH Event:
1. Make a change in your GitHub repo
2. Commit and push:
   ```bash
   git add .
   git commit -m "Test push"
   git push
   ```
3. Check:
   - Backend logs should show: `Received GitHub event: push`
   - UI should update within 15 seconds showing the push event

### Test PULL_REQUEST Event:
1. Create a new branch:
   ```bash
   git checkout -b test-branch
   git push -u origin test-branch
   ```
2. Go to GitHub → Create Pull Request
3. Check:
   - Backend logs should show: `Received GitHub event: pull_request`
   - UI should show the pull request event

### Test MERGE Event:
1. Merge the pull request on GitHub
2. Check:
   - Backend logs should show: `Received GitHub event: pull_request` with `merged: true`
   - UI should show the merge event

---

## Troubleshooting

### Backend Issues:

**"Connection refused" or MongoDB errors:**
- Check MongoDB is running (if local)
- Verify MongoDB URI in `.env` is correct
- For Atlas: Check IP whitelist and credentials

**"Module not found" errors:**
- Run: `pip install -r requirements.txt`

### GitHub Webhook Issues:

**Webhook not receiving events:**
- Verify ngrok is running and URL is correct
- Check webhook URL in GitHub settings
- Check backend is running on port 5000
- View webhook delivery logs in GitHub (Settings → Webhooks → Recent Deliveries)

**"404 Not Found" in webhook delivery:**
- Ensure URL ends with `/webhook`
- Check backend routes are registered correctly

### Frontend Issues:

**"Unable to fetch events":**
- Check backend is running
- Verify API URL in `.env` matches backend URL
- Check browser console for CORS errors
- Ensure backend has CORS enabled (already configured)

**UI not updating:**
- Check browser console for errors
- Verify polling is working (check Network tab)
- Ensure backend `/events` endpoint returns data

---

## Manual Checklist

- [ ] MongoDB set up (Atlas or local)
- [ ] Backend `.env` file configured with MongoDB URI
- [ ] Backend dependencies installed (`pip install -r requirements.txt`)
- [ ] Backend running (`python app.py`)
- [ ] ngrok running and URL copied
- [ ] GitHub webhook configured with ngrok URL
- [ ] Frontend dependencies installed (`npm install`)
- [ ] Frontend `.env` configured (optional)
- [ ] Frontend running (`npm start`)
- [ ] Tested push event
- [ ] Tested pull request event
- [ ] Tested merge event

---

## Quick Reference

### Backend URLs:
- Health check: `http://localhost:5000/health`
- Webhook endpoint: `http://localhost:5000/webhook` (or ngrok URL)
- Events API: `http://localhost:5000/events`

### Frontend:
- UI: `http://localhost:3000`
- Polls `/events` every 15 seconds

### MongoDB:
- Database: `github_webhooks`
- Collection: `events`

---

## Next Steps After Setup

1. **Keep ngrok running** while testing (URL changes on restart)
2. **Monitor backend logs** for webhook events
3. **Check MongoDB** to verify data is being stored:
   ```bash
   # If using local MongoDB:
   mongosh github_webhooks
   db.events.find().pretty()
   ```
4. **View events in UI** - should auto-update every 15 seconds

---

## Production Considerations

For production deployment:
- Use a fixed domain instead of ngrok
- Set up proper GitHub webhook secret validation
- Use environment-specific MongoDB instances
- Deploy backend to a cloud service (Heroku, AWS, etc.)
- Deploy frontend to a hosting service (Vercel, Netlify, etc.)
- Set up proper error monitoring and logging
