# 🚀 Quick Start for Beginners

This is a simplified guide for those creating a bot for the first time.

## Step 1: Creating a bot in Telegram

1. Open Telegram on your phone or computer
2. Find the bot [@BotFather](https://t.me/BotFather)
3. Send him the `/newbot` command
4. Come up with a name for the bot (e.g., "Aleph Bet Foresight Summit EN")
5. Come up with a username (must end with `bot`, e.g., `AlephBetForesightSummitENbot`)
6. **IMPORTANT:** Copy the token that BotFather gives you (looks like: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`)

## Step 2: Running the bot locally (for testing)

### On Windows:

1. Open PowerShell in the project folder
2. Create a virtual environment:
```powershell
python -m venv venv
.\venv\Scripts\activate
```

3. Install dependencies:
```powershell
pip install -r requirements.txt
```

4. Create a `.env` file (copy `.env.example`):
```powershell
copy .env.example .env
```

5. Open the `.env` file in notepad and paste your token:
```
TELEGRAM_BOT_TOKEN=your_token_from_BotFather
```

6. Run the bot:
```powershell
python bot.py
```

7. If everything is correct, you'll see: `Bot started!`

8. Open Telegram, find your bot and send `/start`

## Step 3: Upload to GitHub

1. Register on [GitHub](https://github.com), if you haven't already
2. Create a new repository:
   - Click "+" in the upper right corner
   - Select "New repository"
   - Name: `alephbet-foresight-summit-en-bot`
   - Check "Private" (if you don't want the code to be public)
   - Click "Create repository"

3. In PowerShell in the project folder, execute:
```powershell
git init
git add .
git commit -m "First commit"
git branch -M main
git remote add origin https://github.com/your-username/alephbet-foresight-summit-en-bot.git
git push -u origin main
```

## Step 4: Deploy to Render (free hosting)

1. Go to [Render.com](https://render.com)
2. Click "Get Started" and sign in via GitHub
3. Give Render access to your repositories
4. On Render's main page, click "New +" → "Background Worker"
5. Select the repository `alephbet-foresight-summit-en-bot`
6. Fill in the settings:
   - **Name**: `alephbet-summit-en` (any name)
   - **Region**: select the nearest region
   - **Branch**: `main`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot.py`
7. Click "Advanced" and add an environment variable:
   - **Key**: `TELEGRAM_BOT_TOKEN`
   - **Value**: your token from BotFather
8. Select the "Free" plan
9. Click "Create Background Worker"

Render will start deploying. This will take 2-3 minutes.

## Step 5: Verification

1. Open Telegram
2. Find your bot
3. Send `/start`
4. The bot should respond with participant type selection buttons

## ⚠️ Important Notes

### About Render's free tier:
- Bot may "sleep" after 15 minutes of inactivity
- First response after "sleep" may be slow
- SQLite database will reset on restart

### For permanent data storage:
Create a free PostgreSQL database on Render:
1. On Render: "New +" → "PostgreSQL"
2. Select Free plan
3. After creation, copy "Internal Database URL"
4. In the project, you'll need to modify `database.py` to work with PostgreSQL

But for starters, SQLite is perfectly fine for testing!

## 🆘 If something doesn't work

### Bot doesn't respond:
- Check that the token is correct (in `.env` and in Render)
- Go to Render → your service → "Logs" tab and look for errors

### Error installing dependencies:
- Make sure Python 3.9 or newer is installed
- Try: `python --version`

### Error "TELEGRAM_BOT_TOKEN not found":
- Make sure the `.env` file is created and contains the token
- On Render, check that the environment variable is added

## 📞 Testing the bot

After launch, try:
1. `/start` - begin registration
2. Select participant type
3. Select date
4. Check that you received the QR code
5. `/menu` - open menu

## 🎉 Congratulations!

You've created and launched your first Telegram bot!

## What's next?

- Customize texts in `bot.py` for your summit
- Add real Zoom integration
- Set up meeting reminders
- Add admin panel for management
