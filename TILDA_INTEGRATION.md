# 🌐 Tilda Integration

Guide to connecting the bot to a Tilda website.

## How it Works

When a user clicks the "Register" button on your Tilda website, they are redirected to Telegram to your bot.

## Step 1: Get Bot Link

After creating the bot with @BotFather, your link will look like:
```
https://t.me/your_bot_username
```

For example, if bot username is `AlephBetForesightSummitENbot`, then the link:
```
https://t.me/AlephBetForesightSummitENbot
```

## Step 2: Create Button in Tilda

### Option 1: Simple Button (recommended for starters)

1. In Tilda editor, add a "Button" block (BF001, BU001, or any other)
2. In button settings:
   - **Text**: "Register for Summit" or "Sign Up"
   - **Link**: `https://t.me/your_bot_username?start=registration`
   - **Open in new window**: ✅ Yes

The `?start=registration` parameter can be used later for analytics.

### Option 2: Three Different Buttons with Labels

If you want to track where the user came from:

**Button 1 - Telegram:**
```
https://t.me/your_bot_username?start=from_telegram
```

**Button 2 - WhatsApp (not working yet):**
```
#  (leave empty or link to "Coming Soon" page)
```

**Button 3 - Email (not working yet):**
```
#  (leave empty or link to "Coming Soon" page)
```

## Step 3: Track Source (optional)

If you used `?start=...` parameters, you can modify the bot to track the source:

In the `bot.py` file, in the `start()` function add:

```python
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Start the bot - show participant type selection"""
    user = update.effective_user
    
    # Get start parameter
    if context.args:
        source = context.args[0]  # e.g., "from_telegram", "from_site"
        logger.info(f"User {user.id} came from source: {source}")
        # Can save to database for analytics
    
    # ... rest of code
```

## Step 4: Beautiful Button Styling

### Example code for Zero Block in Tilda:

If you want to create a beautiful button with Telegram icon:

1. Add "Zero Block" block (T396)
2. Add HTML button:

```html
<a href="https://t.me/your_bot_username?start=registration" 
   target="_blank"
   style="
     display: inline-flex;
     align-items: center;
     gap: 10px;
     background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
     color: white;
     padding: 15px 30px;
     border-radius: 25px;
     text-decoration: none;
     font-size: 18px;
     font-weight: bold;
     transition: transform 0.2s;
   "
   onmouseover="this.style.transform='scale(1.05)'"
   onmouseout="this.style.transform='scale(1)'">
   
   <svg width="24" height="24" viewBox="0 0 24 24" fill="white">
     <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm4.64 6.8c-.15 1.58-.8 5.42-1.13 7.19-.14.75-.42 1-.68 1.03-.58.05-1.02-.38-1.58-.75-.88-.58-1.38-.94-2.23-1.5-.99-.65-.35-1.01.22-1.59.15-.15 2.71-2.48 2.76-2.69.01-.03.01-.14-.07-.2-.08-.06-.19-.04-.27-.02-.12.03-1.99 1.27-5.62 3.72-.53.37-.87.56-1.15.56-.38-.01-1.11-.21-1.65-.39-.67-.22-1.2-.34-1.15-.72.03-.2.24-.4.63-.61 2.47-1.08 4.12-1.79 4.96-2.13 2.36-.98 2.85-1.15 3.17-1.15.07 0 .23.02.33.12.08.08.1.19.11.27-.01.06-.01.24-.01.24z"/>
   </svg>
   
   Register via Telegram
</a>
```

## Step 5: Testing

1. Save and publish the site in Tilda
2. Open the site in browser
3. Click the "Register" button
4. Should open Telegram with your bot
5. Click "Start" or "/start"
6. Check the entire registration process

## 💡 UX Tips

### Before the button add:

1. **Heading:**
   > "Summit Registration in One Click"

2. **Subheading:**
   > "Choose a convenient communication method and complete quick registration"

3. **Benefit Icons:**
   - ⚡ Quick - 2 minutes
   - 🎫 Personal certificate
   - 📅 Choose convenient meeting date
   - 🔒 Safe and confidential

### After the button add:

> "After registration you will receive a personal certificate number and QR code for summit participation"

## 🎨 Button Design Options

### Minimalist:
```
Background: #0088cc (Telegram blue)
Text: white
Shape: rounded corners (border-radius: 8px)
Size: 180x50px
```

### Expressive:
```
Background: gradient (#667eea → #764ba2)
Text: white + icon
Shape: pill (border-radius: 25px)
Size: 220x55px
Effect: hover with zoom
```

### Contrasting:
```
Background: black or dark blue
Text: gold or white
Border: gold 2px
Shape: classic (border-radius: 4px)
```

## 📱 Mobile Version

Make sure that:
- Button is clearly visible on mobile devices
- Button size is at least 44x44px (Apple recommendation)
- Button is in the thumb zone
- Text is readable (minimum 16px)

## ⚠️ Important

1. **Don't forget to replace** `your_bot_username` with your bot's real username
2. **Test** on different devices (computer, phone)
3. **Make sure** the bot is running on Render before publishing the site

## 🔮 Future Improvements

After launching the Telegram version, you can add:
- WhatsApp bot via Twilio
- Email registration with form
- Traffic analytics in Google Analytics
