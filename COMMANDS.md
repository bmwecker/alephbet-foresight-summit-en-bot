# 📋 Command Cheat Sheet

Quick reference for all bot-related commands.

## 🤖 Bot Commands for Users

| Command | Description |
|---------|----------|
| `/start` | Begin registration (or show info if already registered) |
| `/menu` | Open participant menu with information |
| `/cancel` | Cancel current operation |

## 💻 Development Commands

### Initial Setup:

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
.\venv\Scripts\activate

# Activate virtual environment (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create configuration file
copy .env.example .env

# Run bot locally
python bot.py
```

### Git Commands:

```bash
# Initialize repository
git init

# Add all files
git add .

# Make commit
git commit -m "Initial commit"

# Connect remote repository
git remote add origin https://github.com/your-username/alephbet-foresight-summit-en-bot.git

# Rename branch to main
git branch -M main

# Upload to GitHub
git push -u origin main
```

### Update After Changes:

```bash
# Check status
git status

# Add changed files
git add .

# Make commit
git commit -m "Description of changes"

# Upload to GitHub
git push
```

## 🔧 Useful Python Commands

```powershell
# Check Python version
python --version

# Update pip
python -m pip install --upgrade pip

# Install new library
pip install library-name

# Update requirements.txt after adding libraries
pip freeze > requirements.txt

# Exit virtual environment
deactivate
```

## 🗄️ Working with Database

### View data in SQLite:

```powershell
# Install SQLite Browser (GUI)
# Download from: https://sqlitebrowser.org/

# Or via command line:
sqlite3 summit_bot.db

# Inside SQLite:
.tables                              # Show all tables
SELECT * FROM participants;          # Show all participants
SELECT COUNT(*) FROM participants;   # Number of participants
.exit                                # Exit
```

## 🚀 Render Commands

### Via Web Interface:

1. **View Logs:**
   - Go to your service on Render
   - "Logs" tab
   - All bot errors and messages are visible here

2. **Restart:**
   - "Manual Deploy" tab
   - "Deploy latest commit" button

3. **Change Environment Variables:**
   - "Environment" tab
   - Add/change variables
   - Save (service will automatically restart)

## 📊 Bot Administration

### Add command for statistics:

In `bot.py` add:

```python
async def admin_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Statistics for administrator (only for your ID)"""
    ADMIN_ID = 123456789  # Replace with your Telegram ID
    
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("You don't have access to this command.")
        return
    
    participants = db.get_all_participants()
    total = len(participants)
    individual = len([p for p in participants if p['participant_type'] == 'individual'])
    organization = len([p for p in participants if p['participant_type'] == 'organization'])
    
    text = f"""📊 *Registration Statistics*
    
Total participants: {total}
👤 Individuals: {individual}
🏢 Organizations: {organization}

Last 5 registrations:
"""
    
    for p in participants[:5]:
        date = p['registration_date'][:10]
        text += f"\n#{p['certificate_number']} - {p['first_name']} ({date})"
    
    await update.message.reply_text(text, parse_mode='Markdown')

# Add to main():
application.add_handler(CommandHandler("admin", admin_stats))
```

### Find your Telegram ID:

1. Find the bot [@userinfobot](https://t.me/userinfobot)
2. Send him any message
3. He will send you your ID

## 🔍 Debugging

### If bot doesn't respond:

```powershell
# Check that .env file is created and contains token
cat .env

# Check that all dependencies are installed
pip list

# Run with verbose logging
python bot.py
```

### If error on startup:

```powershell
# Reinstall dependencies
pip uninstall -r requirements.txt -y
pip install -r requirements.txt

# Check Python version (need 3.9+)
python --version
```

## 📱 Testing

### Pre-launch checklist:

- [ ] Bot token specified in `.env`
- [ ] All dependencies installed
- [ ] Bot running (locally or on Render)
- [ ] `/start` command tested
- [ ] Both participant types checked
- [ ] QR codes generated
- [ ] Dates displayed correctly
- [ ] `/menu` working
- [ ] Information sections opening

### Test scenarios:

1. **New user:**
   - `/start` → type selection → date selection → certificate receipt

2. **Repeat registration:**
   - `/start` → should show already registered

3. **Text input instead of button:**
   - `/start` → type text instead of pressing button → should ask to press button

4. **Menu:**
   - `/menu` → check all sections

## 🎯 Quick Links

- [BotFather](https://t.me/BotFather) - bot creation
- [Render Dashboard](https://dashboard.render.com) - hosting management
- [GitHub](https://github.com) - code storage

## 💡 Useful Resources

- [python-telegram-bot Documentation](https://docs.python-telegram-bot.org/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [SQLite Tutorial](https://www.sqlitetutorial.net/)
- [Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf)
