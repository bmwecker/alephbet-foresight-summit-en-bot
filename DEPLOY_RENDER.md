# 🚀 Detailed Render Deployment Guide

This guide will walk you through the entire process of hosting your bot on Render's free hosting.

## 📋 What You'll Need

1. ✅ [GitHub](https://github.com) account (free)
2. ✅ [Render](https://render.com) account (free)
3. ✅ Your Telegram bot token from @BotFather
4. ✅ Project code in GitHub repository

---

## Step 1: Prepare Code on GitHub

### 1.1. Initialize Git Repository

Open PowerShell in the project folder:

```powershell
# Check that you're in the correct folder
cd summit-registration-bot-en

# Initialize Git repository
git init
```

**What this does:** Creates a local Git repository in your folder.

### 1.2. Add Files to Git

```powershell
# Add all project files
git add .

# Check that files are added
git status
```

**What you'll see:** List of files in green - this means they're ready to commit.

### 1.3. Create First Commit

```powershell
# Create commit with description
git commit -m "Initial commit: Telegram bot for summit registration"
```

**Important:** If this is your first time with Git, it may ask you to specify name and email:

```powershell
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

### 1.4. Create Repository on GitHub

1. Open browser and go to [GitHub.com](https://github.com)
2. Sign in to your account (or create a new one if you don't have one)
3. Click **"+"** in the upper right corner → **"New repository"**

4. **Fill in the form:**
   - **Repository name:** `alephbet-foresight-summit-en-bot`
   - **Description:** (optional) "Telegram bot for automatic summit registration"
   - **Public/Private:** Select **Private** if you don't want the code to be public
   - **DON'T check** "Initialize this repository with..."
   
5. Click **"Create repository"**

### 1.5. Link Local Repository with GitHub

After creating the repository, GitHub will show instructions. Copy commands or use these:

```powershell
# IMPORTANT: Replace YOUR_USERNAME with your GitHub username!
git remote add origin https://github.com/YOUR_USERNAME/alephbet-foresight-summit-en-bot.git

# Rename branch to main
git branch -M main

# Upload code to GitHub
git push -u origin main
```

**If Git asks for login and password:**
- GitHub no longer accepts passwords for HTTPS
- You need a **Personal Access Token**
- Instructions below ⬇️

#### 🔑 How to create Personal Access Token:

1. On GitHub: **Settings** (your profile) → **Developer settings** → **Personal access tokens** → **Tokens (classic)**
2. Click **"Generate new token"** → **"Generate new token (classic)"**
3. **Note:** "Render Bot Deploy"
4. **Expiration:** 90 days (or No expiration)
5. **Scopes:** Check **repo** (full repository access)
6. Click **"Generate token"**
7. **IMPORTANT:** Copy the token! It won't be shown again!

Use this token instead of password when doing `git push`.

### 1.6. Verification

Refresh your repository page on GitHub - you should see all project files!

---

## Step 2: Register on Render

### 2.1. Create Account

1. Open [Render.com](https://render.com)
2. Click **"Get Started"** or **"Sign Up"**
3. **Recommended:** Click **"GitHub"** to sign in via GitHub
   - This automatically links accounts
   - Render will be able to see your repositories

4. Allow Render access to your repositories

### 2.2. Email Confirmation

Render will send an email to your address. Open it and confirm email.

---

## Step 3: Create Service on Render

### 3.1. Create Background Worker

1. On Render's main page, click **"New +"** (blue button in upper right)
2. In the dropdown menu, select **"Background Worker"**

   > **Why Background Worker?** Telegram bots run continuously in the background, they're not web servers.

### 3.2. Connect Repository

1. In the **"Connect a repository"** list, find `alephbet-foresight-summit-en-bot`
   
   **If you don't see the repository:**
   - Click **"Configure account"** on the right
   - Choose which repositories to allow (All repositories or selected ones)
   - Save and return to Render

2. Click **"Connect"** next to your repository

### 3.3. Configure Service

Render will open a settings page. Fill in the fields:

#### **Basic Settings:**

| Field | Value | Explanation |
|------|----------|-----------|
| **Name** | `alephbet-summit-en` | Any name (no spaces) |
| **Region** | `Frankfurt (EU Central)` | Choose nearest region |
| **Branch** | `main` | Git branch for deployment |
| **Root Directory** | _(leave empty)_ | Code in repository root |
| **Environment** | `Python 3` | Automatically detected |
| **Build Command** | `pip install -r requirements.txt` | Command to install dependencies |
| **Start Command** | `python bot.py` | Bot start command |

#### **Advanced Settings (click "Advanced"):**

1. Click **"Advanced"** at bottom of page

2. **Add environment variables:**
   
   Click **"Add Environment Variable"**:
   
   | Key | Value |
   |-----|-------|
   | `TELEGRAM_BOT_TOKEN` | YOUR_TOKEN_FROM_BOTFATHER |
   | `PYTHON_VERSION` | `3.11.0` |

   **Where to get token:**
   - Open Telegram
   - Find [@BotFather](https://t.me/BotFather)
   - If you created bot earlier: send `/mybots` → select bot → `API Token`
   - Copy token (looks like `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`)

3. **Auto-Deploy:** `Yes` (enabled by default)
   - Bot will automatically update on new commits to GitHub

### 3.4. Choose Plan

Scroll down to **"Instance Type"**:

- Select **"Free"** ($0/month)
- Free tier limitations:
  - 750 hours per month (enough for 24/7 operation)
  - May "sleep" after 15 minutes of inactivity
  - 512 MB RAM
  - Shared CPU

**This is more than enough for the bot!**

### 3.5. Create Service

Click **"Create Background Worker"** at bottom of page.

---

## Step 4: Wait for Deployment

### 4.1. Deployment Process

Render will start automatic process:

1. **Clone repository** (~5-10 sec)
   ```
   Cloning repository...
   ```

2. **Install dependencies** (~30-60 sec)
   ```
   pip install -r requirements.txt
   Installing python-telegram-bot...
   Installing qrcode...
   ```

3. **Start bot** (~5 sec)
   ```
   python bot.py
   Bot started!
   ```

### 4.2. View Logs

In the **"Logs"** tab (on the left) you'll see the process in real-time:

```
==> Cloning from https://github.com/YOUR_USERNAME/alephbet-foresight-summit-en-bot...
==> Checking out commit abcd1234 in branch main
==> Building...
==> Running 'pip install -r requirements.txt'
Collecting python-telegram-bot==21.10
...
==> Build successful 🎉
==> Starting service...
==> Bot started!
```

**If you see "Bot started!" - everything works! ✅**

---

## Step 5: Test the Bot

### 5.1. Testing in Telegram

1. Open Telegram
2. Find your bot by username (that you created in BotFather)
3. Click **"Start"** or send `/start`
4. Bot should respond with participant type selection!

### 5.2. If Bot Doesn't Respond

**Check logs on Render:**

1. On service page → **"Logs"** tab
2. Look for errors (in red)

**Common Errors:**

#### ❌ Error: "TELEGRAM_BOT_TOKEN not found"
```
logger.error("TELEGRAM_BOT_TOKEN not found in environment variables!")
```

**Solution:**
1. **"Environment"** tab → check that `TELEGRAM_BOT_TOKEN` variable is added
2. If not - add: Key: `TELEGRAM_BOT_TOKEN`, Value: your token
3. Save → service will automatically restart

#### ❌ Error: "ModuleNotFoundError: No module named 'telegram'"
```
ModuleNotFoundError: No module named 'telegram'
```

**Solution:**
1. Check that `requirements.txt` file is in repository
2. Check that Build Command is: `pip install -r requirements.txt`
3. **"Settings"** tab → **"Build Command"** → fix → **"Save Changes"**

#### ❌ Error: "Conflict: terminated by other getUpdates"
```
telegram.error.Conflict: Conflict: terminated by other getUpdates request
```

**Solution:**
- Bot is running in two places simultaneously (locally and on Render)
- Stop local version (Ctrl+C in terminal)
- Wait 30 seconds and bot on Render will work

---

## Step 6: Bot Management

### 6.1. View Status

On your service's main page on Render:

- 🟢 **Live** - bot is running
- 🟡 **Building** - deployment in progress
- 🔴 **Failed** - deployment error

### 6.2. Manual Restart

If you need to restart the bot:

1. **"Manual Deploy"** tab (upper right)
2. **"Deploy latest commit"** button
3. Wait 1-2 minutes

### 6.3. Stop Bot

1. **"Settings"** tab (lower left)
2. Scroll down to **"Suspend Service"**
3. Click **"Suspend"**

**Bot will stop but won't be deleted. Can resume anytime.**

### 6.4. Update Code

When you change code locally:

```powershell
# Add changes
git add .

# Commit with description
git commit -m "Description of changes"

# Upload to GitHub
git push
```

**Render automatically:**
1. Sees new commit on GitHub
2. Starts new deployment
3. Updates bot (~1-2 minutes)

---

## 📊 Bot Monitoring

### Real-time Logs

**"Logs"** tab shows:
- When users interact with bot
- Errors (if any)
- System messages

**Useful logs:**
```
2025-10-05 12:34:56 - INFO - User 123456789 started registration
2025-10-05 12:35:10 - INFO - New registration: John, type: individual
2025-10-05 12:35:15 - INFO - QR code created: cert_1_123456789.png
```

### Metrics

**"Metrics"** tab shows:
- CPU usage
- Memory usage
- Uptime

**On free tier this is sufficient for monitoring.**

---

## ✅ Successful Deployment Checklist

- [ ] Repository created on GitHub
- [ ] Code uploaded to repository (`git push`)
- [ ] Render account created and linked to GitHub
- [ ] Background Worker created
- [ ] `TELEGRAM_BOT_TOKEN` variable added
- [ ] Build Command: `pip install -r requirements.txt`
- [ ] Start Command: `python bot.py`
- [ ] Deployment completed successfully (status: Live)
- [ ] Logs show "Bot started!"
- [ ] Bot responds in Telegram to `/start`

**If all items completed - congratulations, your bot is working! 🎉**

---

## 📞 Additional Help

### Official Documentation:
- [Render Docs - Background Workers](https://render.com/docs/background-workers)
- [Python on Render](https://render.com/docs/deploy-python)

### Useful Links:
- [Render Dashboard](https://dashboard.render.com) - service management
- [Render Status](https://status.render.com) - Render service status
- [Community Forum](https://community.render.com) - support forum

---

**Good luck with the summit! 🚀**
