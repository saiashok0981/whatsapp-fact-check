# VeriFact Deployment Guide

This guide walks you through deploying VeriFact from scratch.

## ✅ Pre-Deployment Checklist

Before deploying, ensure you have:

- [ ] Google Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
- [ ] Meta Developer account with WhatsApp app created
- [ ] WhatsApp access token and phone number ID
- [ ] Render account (free)
- [ ] GitHub account
- [ ] Git installed on your machine

## 📦 Step 1: Prepare Your Code

### 1.1 Verify Project Structure

Ensure your project has these files:

```
Vital-step/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── DEPLOYMENT.md
```

### 1.2 Test Locally (Optional but Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env
# Edit .env with your credentials

# Run server
uvicorn main:app --reload --port 8000
```

Visit `http://localhost:8000/docs` - you should see FastAPI's auto-generated docs.

## 🐙 Step 2: Push to GitHub

```bash
# Initialize Git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: VeriFact WhatsApp fact-checker"

# Create a new repository on GitHub (use GitHub website)
# Then connect it:
git remote add origin https://github.com/your-username/verifact-bot.git

# Push
git push -u origin main
```

> **Note**: Make sure `.env` is listed in `.gitignore` to avoid committing secrets!

## 🚀 Step 3: Deploy to Render

### 3.1 Create Web Service

1. Go to [https://render.com/](https://render.com/)
2. Sign in (or create account)
3. Click **"New"** in top right
4. Select **"Web Service"**

### 3.2 Connect GitHub

1. Click **"Connect account"** under GitHub
2. Authorize Render to access your repositories
3. Select your `verifact-bot` repository

### 3.3 Configure Service

Fill in the following settings:

| Field | Value |
|-------|-------|
| **Name** | `verifact-bot` (or your choice) |
| **Region** | Choose closest to your location |
| **Branch** | `main` |
| **Root Directory** | *(leave empty)* |
| **Runtime** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `uvicorn main:app --host 0.0.0.0 --port 10000` |

### 3.4 Set Environment Variables

Scroll down to **"Environment Variables"** section and add:

| Key | Value |
|-----|-------|
| `GEMINI_API_KEY` | Your Gemini API key from Google AI Studio |
| `WHATSAPP_TOKEN` | Your Meta access token |
| `PHONE_NUMBER_ID` | Your WhatsApp phone number ID |
| `VERIFY_TOKEN` | `blue_pencil_case` (or your custom token) |

> **Important**: These are sensitive. Never commit them to GitHub!

### 3.5 Deploy

1. Select **"Free"** plan
2. Click **"Create Web Service"**
3. Wait 2-3 minutes for deployment
4. Look for "Live" status with a green dot
5. **Copy your Render URL** (e.g., `https://verifact-bot.onrender.com`)

## 📞 Step 4: Connect WhatsApp

### 4.1 Configure Webhook

1. Go to [https://developers.facebook.com/](https://developers.facebook.com/)
2. Select your WhatsApp app
3. Navigate to **WhatsApp** → **Configuration** (left sidebar)
4. Find **Webhook** section
5. Click **"Edit"**

### 4.2 Enter Webhook Details

| Field | Value |
|-------|-------|
| **Callback URL** | `https://verifact-bot.onrender.com/webhook` |
| **Verify Token** | `blue_pencil_case` *(must match your env var)* |

6. Click **"Verify and Save"**
7. You should see a **green checkmark** ✅

### 4.3 Subscribe to Messages

1. Under **Webhook Fields**, click **"Manage"**
2. Check the box next to **`messages`**
3. Click **"Save"**

## 🧪 Step 5: Test Your Bot

### 5.1 Send Test Message

1. Find your test WhatsApp number in Meta dashboard
2. Save it to your phone contacts
3. Open WhatsApp and message the number:

```
NASA just announced they found dinosaurs on Mars
```

4. You should receive a response within 5 seconds:

```
❌ FALSE

Summary: There is no evidence or announcement from NASA 
regarding dinosaurs on Mars...

Source: https://www.nasa.gov/mars-exploration
```

### 5.2 Test Image Support

1. Screenshot a fake news headline
2. Send the image to the bot
3. It should analyze the image and return a verdict

## ⏰ Step 6: Keep-Alive Setup (Prevent Cold Starts)

Render's free tier sleeps after 15 minutes of inactivity.

### Option 1: UptimeRobot (Recommended)

1. Go to [https://uptimerobot.com/](https://uptimerobot.com/)
2. Sign up (free)
3. Click **"Add New Monitor"**
4. Configure:
   - **Monitor Type**: HTTP(s)
   - **Friendly Name**: VeriFact Keep-Alive
   - **URL**: `https://verifact-bot.onrender.com/webhook`
   - **Monitoring Interval**: 5 minutes (free tier allows 5 min)
5. Click **"Create Monitor"**

### Option 2: Cron-job.org

1. Go to [https://cron-job.org/](https://cron-job.org/)
2. Sign up
3. Create a job that pings your URL every 10 minutes

## 🔐 Step 7: Production Token (Permanent)

The default WhatsApp token expires in **24 hours**. For production:

### 7.1 Create System User

1. Go to **Meta Business Suite** → [https://business.facebook.com/](https://business.facebook.com/)
2. Click **Settings** (gear icon)
3. Navigate to **Users** → **System Users**
4. Click **"Add"**
5. Name it "VeriFact Bot" and assign Admin role

### 7.2 Generate Permanent Token

1. Click on the newly created system user
2. Click **"Generate New Token"**
3. Select your WhatsApp app
4. Choose permissions:
   - ✅ `whatsapp_business_messaging`
   - ✅ `whatsapp_business_management`
5. Click **"Generate Token"**
6. **Copy the token immediately** (shown only once!)

### 7.3 Update Render

1. Go to your Render dashboard
2. Select your `verifact-bot` service
3. Navigate to **Environment** tab
4. Update `WHATSAPP_TOKEN` with the new permanent token
5. The service will automatically redeploy

## 🛠️ Troubleshooting

### Issue: Webhook Verification Failed (403)

**Symptoms**: Red X next to webhook in Meta dashboard

**Solutions**:
- Ensure `VERIFY_TOKEN` in Render matches exactly what you entered in Meta
- Check Render logs for errors: Dashboard → Logs tab
- Verify your Render URL is correct and accessible

### Issue: Bot Doesn't Respond

**Symptoms**: Message sent but no reply

**Solutions**:
1. Check Render status - is it "Live"?
2. View Render logs for errors
3. Ensure `messages` webhook field is checked in Meta
4. Verify environment variables are set correctly
5. Test the endpoint: `curl https://your-app.onrender.com/webhook`

### Issue: "Failed to download image"

**Symptoms**: Text works but images fail

**Solutions**:
- Check `WHATSAPP_TOKEN` has correct permissions
- Verify Meta API version (should be v18.0)
- Check Render logs for specific error

### Issue: Slow Response (>30 seconds)

**Symptoms**: Messages time out or arrive very late

**Cause**: Render cold start (server was sleeping)

**Solutions**:
- Set up UptimeRobot keep-alive (see Step 6)
- Upgrade to Render paid tier for always-on hosting

### Issue: "AI can't process this"

**Symptoms**: Bot returns error for valid messages

**Solutions**:
- Check Gemini API quota (15 RPM on free tier)
- Verify `GEMINI_API_KEY` is valid
- Check Google AI Studio for API status

## 📊 Monitoring Your Bot

### View Logs

**Render Dashboard**:
1. Go to your service
2. Click **"Logs"** tab
3. See real-time output

### Check Status

```bash
# Ping endpoint
curl https://verifact-bot.onrender.com/webhook

# Should return:
{"detail":"Verification failed"} (403)
# This is expected without proper query params
```

## 🎉 Success Checklist

- [x] Code deployed to Render with "Live" status
- [x] Webhook verified in Meta (green checkmark)
- [x] Test text message returns fact-check result
- [x] Test image message is analyzed correctly
- [x] Response time < 10 seconds
- [x] UptimeRobot configured to prevent cold starts
- [x] Permanent system user token generated (for 24+ hour operation)

## 📈 Next Steps

Once your MVP is working:

1. **Scale**: Implement request queuing for >15 RPM
2. **Enhance**: Add multilingual support
3. **Optimize**: Cache common fake news images by hash
4. **Monitor**: Set up error alerting (e.g., Sentry)
5. **Production**: Get WhatsApp Business verification for public number

---

**Need help?** Check the [README.md](README.md) or open an issue on GitHub.
