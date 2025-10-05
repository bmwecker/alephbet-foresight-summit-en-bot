# 🚀 Render - Quick Cheat Sheet

## 📝 Step-by-Step Instructions (Brief)

### 1️⃣ Upload to GitHub (5 minutes)

```powershell
cd summit-registration-bot-en
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/alephbet-foresight-summit-en-bot.git
git branch -M main
git push -u origin main
```

**If it asks for login/password:**
- Create Personal Access Token on GitHub
- Settings → Developer settings → Personal access tokens → Generate new token
- Select scope: `repo`
- Use token instead of password

---

### 2️⃣ Setup on Render.com (3 minutes)

1. **Go to:** [render.com](https://render.com)
2. **Sign in:** via GitHub
3. **Create:** New+ → Background Worker
4. **Select:** repository `alephbet-foresight-summit-en-bot`

---

### 3️⃣ Fill in Fields

| Field | Value |
|------|----------|
| **Name** | `alephbet-summit-en` |
| **Region** | `Frankfurt (EU Central)` |
| **Branch** | `main` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `python bot.py` |

---

### 4️⃣ Environment Variables (IMPORTANT!)

**Click "Advanced" → Add Environment Variable:**

| Key | Value |
|-----|-------|
| `TELEGRAM_BOT_TOKEN` | Your token from @BotFather |
| `PYTHON_VERSION` | `3.11.0` |

**How to get token:**
1. Telegram → find @BotFather
2. Send `/mybots`
3. Select bot → API Token
4. Copy (looks like `1234567890:ABCdef...`)

---

### 5️⃣ Plan

Select: **Free** ($0/month)

---

### 6️⃣ Launch

Click: **Create Background Worker**

Wait 1-2 minutes → status should become **Live** 🟢

---

## ✅ Verification

1. Open Telegram
2. Find your bot
3. Send `/start`
4. Should respond with buttons!

---

## 🔍 View Logs

**On service page → "Logs" tab**

Should show:
```
==> Building...
==> Build successful 🎉
==> Starting service...
==> Bot started!
```

---

## ⚠️ Common Errors

### ❌ "TELEGRAM_BOT_TOKEN not found"
**Solution:** Environment → add `TELEGRAM_BOT_TOKEN` variable

### ❌ "ModuleNotFoundError: No module named 'telegram'"
**Solution:** Build Command should be `pip install -r requirements.txt`

### ❌ "Conflict: terminated by other getUpdates"
**Solution:** Stop local bot (Ctrl+C), wait 30 sec

---

## 🔄 Update Code

```powershell
git add .
git commit -m "Description of changes"
git push
```

Render will automatically deploy changes (~1-2 min)

---

## 🛑 Management

- **Restart:** Manual Deploy → Deploy latest commit
- **Stop:** Settings → Suspend Service
- **Logs:** Logs tab (real-time)
- **Metrics:** Metrics tab (CPU, RAM)

---

## 💰 Free Tier

✅ **What's included:**
- 750 hours/month (enough for 24/7 operation)
- 512 MB RAM
- Automatic deployments

⚠️ **Limitation:**
- May "sleep" after 15 min without activity
- First response after sleep ~10-30 sec

**Great for testing and small load!**

---

## 📞 Full Instructions

See file **DEPLOY_RENDER.md** - everything is described in detail there!

---

## 🎯 Pre-launch Checklist

- [ ] Token from BotFather obtained
- [ ] Code uploaded to GitHub
- [ ] Background Worker created on Render
- [ ] `TELEGRAM_BOT_TOKEN` variable added
- [ ] Build and Start Commands are correct
- [ ] Service status: Live 🟢
- [ ] Logs show: "Bot started!"
- [ ] Bot responds in Telegram

**All done? Congratulations! 🎉**
