# Deployment Guide - Render (Free Tier)

This guide walks you through deploying the AI Career Assistant to Render's free tier.

## Overview

**Architecture on Render:**
```
┌─────────────────┐     ┌─────────────────────────┐
│   Frontend      │────▶│   Render Web Service    │
│   (Static Site) │     │   (FastAPI Backend)     │
│   (Free)        │     │   (Free Tier)           │
└─────────────────┘     └─────────────────────────┘
                                   │
                                   ▼
                         ┌─────────────────┐
                         │   LLM API       │
                         │   (External)    │
                         └─────────────────┘
```

**Note:** On Render free tier, the backend "sleeps" after 15 min of inactivity and takes ~30 seconds to wake up.

---

## Step 1: Prepare Your Code

### 1.1 Update Frontend API URL

Edit `@c:ackslash AI_Future_Predictorackslash ai-career-assistantackslash frontendackslash staticackslash jsackslash app.js`:

```javascript
// Change this line (line ~5)
// const API_BASE_URL = 'http://localhost:8000';

// To your deployed backend URL (you'll get this after Step 2)
const API_BASE_URL = 'https://your-backend-name.onrender.com';
```

**Important:** Do this AFTER you deploy the backend (Step 2) and have the actual URL.

### 1.2 Commit Everything to Git

```bash
cd c:\AI_Future_Predictor\ai-career-assistant

# Initialize git (if not done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: AI Career Assistant ready for deployment"

# Create GitHub repo and push
git remote add origin https://github.com/YOUR_USERNAME/ai-career-assistant.git
git push -u origin main
```

---

## Step 2: Deploy Backend (Web Service)

### 2.1 Sign up on Render

1. Go to https://render.com/
2. Sign up with GitHub
3. Click "New +" → "Web Service"

### 2.2 Configure Web Service

| Setting | Value |
|---------|-------|
| **Name** | `ai-career-backend` (or your choice) |
| **Runtime** | `Python` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT` |
| **Plan** | `Free` |

### 2.3 Add Environment Variables

In the Render dashboard, go to **Environment** section and add:

| Key | Value |
|-----|-------|
| `LLM_API_KEY` | Your actual API key (e.g., `sk-...` or `gsk_...`) |
| `LLM_MODEL` | `gpt-3.5-turbo` or your chosen model |
| `LLM_BASE_URL` | (Optional) For Groq: `https://api.groq.com/openai/v1` |

**Click "Save Changes" and then "Create Web Service"**

### 2.4 Wait for Deploy

- Render will install dependencies and start the service
- You'll get a URL like: `https://ai-career-backend.onrender.com`
- Test it: Visit `https://ai-career-backend.onrender.com/health`
- Should return: `{"status": "healthy", "message": "API is operational"}`

---

## Step 3: Deploy Frontend (Static Site)

### 3.1 Update Frontend Code

Now that you have the backend URL, update `frontend/static/js/app.js`:

```javascript
const API_BASE_URL = 'https://ai-career-backend.onrender.com';
```

Commit and push this change:
```bash
git add frontend/static/js/app.js
git commit -m "Update API URL for production"
git push
```

### 3.2 Create Static Site on Render

1. In Render dashboard, click "New +" → "Static Site"
2. Connect your GitHub repo
3. Configure:

| Setting | Value |
|---------|-------|
| **Name** | `ai-career-frontend` |
| **Branch** | `main` |
| **Build Command** | `echo "No build needed"` |
| **Publish Directory** | `frontend` |
| **Plan** | `Free` |

4. Click **Create Static Site**

### 3.3 Get Frontend URL

- Your frontend will be at: `https://ai-career-frontend.onrender.com`
- Visit it and test the form!

---

## Step 4: Verify Deployment

### Test Checklist:

- [ ] Frontend loads without errors
- [ ] Form can be filled and submitted
- [ ] Loading spinner appears
- [ ] Career plan is generated and displayed
- [ ] Print button works
- [ ] "Generate Another Plan" button works

### Debug Issues:

**Problem:** "API Error" message

**Solution:** 
1. Check browser console (F12 → Console tab)
2. Verify backend health: `https://your-backend.onrender.com/health`
3. Check CORS: Backend allows `*` origins (ok for demo)
4. Check env vars are set in Render dashboard

**Problem:** Backend returns 500 error

**Solution:**
1. Check Render logs: Dashboard → Web Service → Logs
2. Verify `LLM_API_KEY` is correct
3. Test LLM connection: `https://your-backend.onrender.com/api/test-llm`

---

## Step 5: Optional - Custom Domain

Render free tier doesn't support custom domains, but if you upgrade:
- Go to Settings → Custom Domain
- Follow DNS instructions

---

## Cost

| Component | Cost |
|-----------|------|
| Backend (Web Service) | **Free** (sleeps after 15 min inactivity) |
| Frontend (Static Site) | **Free** |
| LLM API Usage | Varies (~$0.002 per request for GPT-3.5) |

**Groq Alternative:** Free tier with 1,500,000 tokens/minute (very generous)

---

## Next Steps After Deployment

1. Update your resume (Step 8)
2. Share the live URL with friends for testing
3. Add Google Analytics to track usage (optional)
4. Consider adding a "feedback" feature

---

## Troubleshooting

### Backend won't start

```
Error: "ModuleNotFoundError: No module named 'fastapi'"
```

**Fix:** Check `requirements.txt` is in root (not backend folder) and contains `fastapi`.

### CORS errors in browser

```
Access to fetch at '...' from origin '...' has been blocked by CORS policy
```

**Fix:** Backend has `allow_origins=["*"]` in `main.py` - this should work. If not, verify backend is actually running.

### LLM API errors

```
Failed to generate career plan: LLM API call failed
```

**Fix:** 
1. Check `LLM_API_KEY` is set correctly in Render env vars
2. If using Groq, make sure `LLM_BASE_URL` is set to `https://api.groq.com/openai/v1`
3. Test with `GET /api/test-llm` endpoint

---

## Alternative: Railway.app

If Render doesn't work for you, Railway is similar:

1. Sign up at https://railway.app/
2. New Project → Deploy from GitHub repo
3. Add same environment variables
4. Railway auto-detects Python and starts the service
5. Static sites work similarly

Railway also has a free tier (no credit card required).
