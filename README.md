# 🕊️ Aleph Bet Foresight Summit Registration Bot

Telegram bot for automating participant registration for the Aleph Bet Foresight Summit. The bot guides users through all registration stages: participant type selection, Zoom meeting scheduling, and certificate issuance with QR code.

## 📋 Features

- ✅ Participant type selection (individual / organization)
- ✅ Automatic unique certificate number generation
- ✅ Personal QR code creation for activation
- ✅ Convenient date selection for Zoom meeting (within 6 business days)
- ✅ Information about participation types and the summit
- ✅ Participant data storage in SQLite
- ✅ Duplicate registration protection
- ✅ Interactive menu with buttons

## 🛠️ Technologies

- **Python 3.9+**
- **python-telegram-bot** - Telegram Bot API integration
- **SQLite** - participant data storage
- **qrcode** - QR code generation
- **python-dotenv** - configuration management

## 📦 Installation

### 1. Clone the repository

```bash
git clone <your-repository>
cd summit-registration-bot-en
```

### 2. Create virtual environment

**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

Open the `.env` file and specify your bot token:

```env
TELEGRAM_BOT_TOKEN=your_token_from_BotFather
```

#### 🤖 How to get a bot token:

1. Open Telegram and find [@BotFather](https://t.me/BotFather)
2. Send the `/newbot` command
3. Follow the instructions:
   - Enter bot name (e.g., "Aleph Bet Foresight Summit EN")
   - Enter bot username (must end with `bot`, e.g., `AlephBetForesightSummitENbot`)
4. Copy the received token and paste it into the `.env` file

### 5. Run the bot locally

```bash
python bot.py
```

If everything is configured correctly, you will see: `Bot started!`

## 🚀 Deploy to Render

[Render](https://render.com) provides free hosting for bots.

### 1. Prepare for deployment

Make sure all files are added to git:

```bash
git add .
git commit -m "Initial commit"
```

### 2. Create a GitHub repository

1. Go to [GitHub](https://github.com)
2. Create a new repository (e.g., `alephbet-foresight-summit-en-bot`)
3. Upload the code:

```bash
git remote add origin https://github.com/your-username/alephbet-foresight-summit-en-bot.git
git branch -M main
git push -u origin main
```

### 3. Configure on Render

1. Go to [Render](https://render.com) and sign in via GitHub
2. Click "New +" → "Background Worker"
3. Select your repository `alephbet-foresight-summit-en-bot`
4. Configure the service:
   - **Name**: `alephbet-summit-en` (or any name)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot.py`
5. Add environment variable:
   - Click "Advanced"
   - Add "Environment Variable":
     - **Key**: `TELEGRAM_BOT_TOKEN`
     - **Value**: your token from BotFather
6. Click "Create Background Worker"

Render will automatically deploy your bot. The process will take a few minutes.

### 4. Check functionality

After successful deployment:
1. Open Telegram
2. Find your bot by username
3. Send the `/start` command

## 📱 Using the bot

### Commands:

- `/start` - begin registration
- `/menu` - open participant menu
- `/cancel` - cancel current operation

### Registration process:

1. **Select participant type**
   - Click "I'm with my people" button (individual)
   - Or "Our organization is with our people" (organization)

2. **Choose Zoom meeting date**
   - Select a convenient date from the offered options (6 business days)

3. **Receive certificate**
   - The bot will issue a certificate number and QR code
   - Save the QR code for activation

4. **Learn about the summit**
   - "Types of Participation" - information about participation formats
   - "About the Summit" - description of goals and objectives

## 📊 Database

The bot uses SQLite for data storage. Database file: `summit_bot.db`

### Structure of participants table:

| Field | Type | Description |
|------|-----|----------|
| id | INTEGER | Unique record ID |
| telegram_id | INTEGER | User's Telegram ID |
| username | TEXT | Telegram username |
| first_name | TEXT | User's first name |
| participant_type | TEXT | Participant type (individual/organization) |
| certificate_number | INTEGER | Certificate number |
| zoom_date | TEXT | Zoom meeting date |
| qr_code_path | TEXT | QR code path |
| registration_date | TEXT | Registration date |
| zoom_attended | INTEGER | Meeting attendance mark |
| participation_form | TEXT | Selected participation format |

## 🔧 Configuration and Extension

### Change number of available days

In `bot.py`, `get_available_dates()` function:

```python
while days_added < 6:  # Change 6 to desired number
```

### Add new information types

In the `info_menu()` function, add new handlers for `callback_data`.

### Zoom API integration

To automatically create meetings, add to `.env`:

```env
ZOOM_API_KEY=your_key
ZOOM_API_SECRET=your_secret
```

And implement meeting creation via Zoom API.

## 📝 Administrative Functions

To view all participants, add to `bot.py`:

```python
async def admin_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Statistics for administrator"""
    participants = db.get_all_participants()
    text = f"📊 Total participants: {len(participants)}\n\n"
    
    for p in participants[:10]:  # Show first 10
        text += f"#{p['certificate_number']} - {p['first_name']} ({p['participant_type']})\n"
    
    await update.message.reply_text(text)

# Add to main():
application.add_handler(CommandHandler("admin", admin_stats))
```

## 🐛 Troubleshooting

### Bot doesn't respond

1. Check that the token is correctly specified in `.env`
2. Make sure the bot is running (locally or on Render)
3. Check logs on Render ("Logs" tab)

### QR codes aren't created

Make sure the `qr_codes/` folder is created and the application has write permissions.

### Database doesn't persist on Render

On Render's free tier, the filesystem is ephemeral. For permanent storage:
- Use PostgreSQL from Render (free up to 1GB)
- Or connect an external database

## 📞 Support

If you have questions or issues:
1. Check the "Troubleshooting" section above
2. Review the bot logs
3. Create an Issue in the repository

## 📄 License

MIT License - use freely for your projects!

## 🎯 Roadmap

- [ ] Zoom API integration
- [ ] WhatsApp support via Twilio
- [ ] Email notifications
- [ ] Admin panel
- [ ] Data export to Excel
- [ ] Multi-language support
- [ ] Meeting reminders

---

Created with ❤️ for the Aleph Bet Foresight Summit
