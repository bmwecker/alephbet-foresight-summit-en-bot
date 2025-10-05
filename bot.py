"""
Telegram bot for Summit registration
Supports participant type selection, Zoom meeting scheduling, and certificate issuance
"""

import os
import logging
from datetime import datetime, timedelta
from typing import Dict
import qrcode
from dotenv import load_dotenv

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
    ContextTypes,
    ConversationHandler
)

from database import Database

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Initialize database
db = Database()

# Conversation states
CHOOSING_TYPE, CHOOSING_DATE, INFO_MENU = range(3)

# Create directory for QR codes
os.makedirs("qr_codes", exist_ok=True)


def generate_qr_code(data: str, filename: str) -> str:
    """Generate QR code"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    filepath = f"qr_codes/{filename}"
    img.save(filepath)
    return filepath


def get_available_dates() -> list:
    """Get available dates for the next 6 business days"""
    dates = []
    current_date = datetime.now()
    days_added = 0
    
    while days_added < 6:
        current_date += timedelta(days=1)
        # Skip weekends (Saturday=5, Sunday=6)
        if current_date.weekday() < 5:
            dates.append(current_date)
            days_added += 1
    
    return dates


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Start the bot - show participant type selection"""
    user = update.effective_user
    
    # Check if user is already registered
    existing_user = db.get_user(user.id)
    if existing_user:
        await update.message.reply_text(
            f"✡️ Shalom, {user.first_name}!\n\n"
            f"You are already registered.\n"
            f"📜 Your certificate number: №{existing_user['certificate_number']}\n\n"
            "Use /menu to access information."
        )
        return ConversationHandler.END
    
    keyboard = [
        [InlineKeyboardButton("🔘 I'm with my people", callback_data="type_individual")],
        [InlineKeyboardButton("🔘 Our organization is with our people", callback_data="type_organization")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "🕊️ Welcome to the Summit registration!\n\n"
        "Please choose who you are:",
        reply_markup=reply_markup
    )
    
    return CHOOSING_TYPE


async def handle_text_input(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle text input instead of button press"""
    keyboard = [
        [InlineKeyboardButton("🔘 I'm with my people", callback_data="type_individual")],
        [InlineKeyboardButton("🔘 Our organization is with our people", callback_data="type_organization")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "🙏 Please select one of the options to continue:",
        reply_markup=reply_markup
    )
    
    return CHOOSING_TYPE


async def participant_type_chosen(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle participant type selection"""
    query = update.callback_query
    await query.answer()
    
    user = query.from_user
    participant_type = query.data.replace("type_", "")
    
    # Save participant type in context
    context.user_data['participant_type'] = participant_type
    context.user_data['participant_type_en'] = (
        "individual" if participant_type == "individual" else "organization"
    )
    
    # Create user in database
    certificate_number = db.create_user(
        telegram_id=user.id,
        username=user.username or "",
        first_name=user.first_name or "",
        participant_type=participant_type
    )
    
    context.user_data['certificate_number'] = certificate_number
    
    # Form greeting based on type
    if participant_type == "individual":
        greeting = (
            "✡️ Shalom! Congratulations — you're with your people!\n\n"
            "🎉 You are invited to a Zoom meeting with the organizing committee for newcomers, "
            "where you will meet the organizers.\n\n"
            "For your convenience, you can choose any meeting day, "
            "but it's important to attend within 6 business days."
        )
    else:
        greeting = (
            "✡️ Shalom! Your organization is with your people!\n\n"
            "🎉 Your team is invited to a Zoom meeting with the organizing committee "
            "for new partners and community representatives.\n\n"
            "For your convenience, you can choose any meeting day "
            "within 6 business days."
        )
    
    await query.edit_message_text(greeting)
    
    # Show available dates
    dates = get_available_dates()
    keyboard = []
    for date in dates:
        date_str = date.strftime("%d.%m.%Y (%A)")
        date_value = date.strftime("%Y-%m-%d")
        # English day names
        weekday_en = {
            'Monday': 'Monday',
            'Tuesday': 'Tuesday',
            'Wednesday': 'Wednesday',
            'Thursday': 'Thursday',
            'Friday': 'Friday'
        }
        day_name = weekday_en.get(date.strftime("%A"), date.strftime("%A"))
        display_text = date.strftime(f"%d.%m.%Y ({day_name})")
        
        keyboard.append([InlineKeyboardButton(display_text, callback_data=f"date_{date_value}")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.message.reply_text(
        "📅 Choose a convenient date for the Zoom meeting:",
        reply_markup=reply_markup
    )
    
    return CHOOSING_DATE


async def date_chosen(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle date selection"""
    query = update.callback_query
    await query.answer()
    
    user = query.from_user
    date_value = query.data.replace("date_", "")
    
    # Save date to database
    db.update_zoom_date(user.id, date_value)
    
    # Generate QR code
    certificate_number = context.user_data['certificate_number']
    qr_data = f"SUMMIT_CERT_{certificate_number}_{user.id}"
    qr_filename = f"cert_{certificate_number}_{user.id}.png"
    qr_path = generate_qr_code(qr_data, qr_filename)
    
    # Save QR code path to database
    db.update_qr_code(user.id, qr_path)
    
    # Format date for display
    date_obj = datetime.strptime(date_value, "%Y-%m-%d")
    weekday_en = {
        0: 'Monday',
        1: 'Tuesday',
        2: 'Wednesday',
        3: 'Thursday',
        4: 'Friday'
    }
    formatted_date = date_obj.strftime(f"%d.%m.%Y ({weekday_en[date_obj.weekday()]})")
    
    await query.edit_message_text(
        f"✅ Excellent! Meeting scheduled for {formatted_date}"
    )
    
    # Send certificate and QR code
    with open(qr_path, 'rb') as qr_file:
        await query.message.reply_photo(
            photo=qr_file,
            caption=(
                f"🎫 Your participant certificate number: №{certificate_number}\n"
                f"📲 QR code for certificate activation\n\n"
                f"⚠️ To activate the certificate, you must attend the Zoom meeting.\n"
                f"After activation, you can choose your participation format in the summit."
            )
        )
    
    # Show information menu
    keyboard = [
        [InlineKeyboardButton("🔹 Types of Participation", callback_data="info_types")],
        [InlineKeyboardButton("🔹 About the Summit", callback_data="info_summit")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.message.reply_text(
        "To get key information, press one of the buttons:",
        reply_markup=reply_markup
    )
    
    return INFO_MENU


async def info_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle information menu selection"""
    query = update.callback_query
    await query.answer()
    
    if query.data == "info_types":
        text = (
            "📋 *Types of Summit Participation*\n\n"
            "1️⃣ *Online Participation (Individual)*\n"
            "   • Access to all online broadcasts\n"
            "   • Participation in general chats\n"
            "   • Participant certificate\n\n"
            "2️⃣ *Offline Participation (Individual)*\n"
            "   • Personal attendance at the event\n"
            "   • All online participation benefits\n"
            "   • Networking with other participants\n"
            "   • Commemorative gifts\n\n"
            "3️⃣ *Organizational Participation*\n"
            "   • Representation of your community/organization\n"
            "   • Speaking opportunities\n"
            "   • Partnership materials\n"
            "   • Special conditions for your team\n\n"
            "💡 The final choice of participation format can be made "
            "after the Zoom meeting with the organizing committee."
        )
    else:  # info_summit
        text = (
            "🌟 *About the Summit*\n\n"
            "The Summit is a unique event that brings together representatives of "
            "Jewish communities, organizations, and all who are connected with their people.\n\n"
            "*Summit Goals:*\n"
            "• Strengthening ties between communities\n"
            "• Sharing experiences and best practices\n"
            "• Discussing current issues\n"
            "• Creating new partnerships\n"
            "• Cultural enrichment\n\n"
            "*Why is this important for you?*\n"
            "• Opportunity to find like-minded people\n"
            "• Access to unique information and resources\n"
            "• Strengthening Jewish identity\n"
            "• Contributing to community development\n\n"
            "📅 The Summit is held annually and brings together hundreds of participants "
            "from around the world."
        )
    
    # Add buttons for repeat viewing
    keyboard = [
        [InlineKeyboardButton("🔹 Types of Participation", callback_data="info_types")],
        [InlineKeyboardButton("🔹 About the Summit", callback_data="info_summit")],
        [InlineKeyboardButton("✅ Finish", callback_data="finish")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(
        text,
        parse_mode='Markdown',
        reply_markup=reply_markup
    )
    
    return INFO_MENU


async def finish(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Complete registration"""
    query = update.callback_query
    await query.answer()
    
    await query.edit_message_text(
        "✅ Registration complete!\n\n"
        "We will send you a reminder about the Zoom meeting one day before the event.\n\n"
        "Use the /menu command to access information at any time.\n\n"
        "See you soon! 🕊️"
    )
    
    return ConversationHandler.END


async def menu_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Menu command to access information"""
    user = update.effective_user
    user_data = db.get_user(user.id)
    
    if not user_data:
        await update.message.reply_text(
            "You are not registered yet. Use /start to register."
        )
        return
    
    keyboard = [
        [InlineKeyboardButton("🔹 Types of Participation", callback_data="info_types")],
        [InlineKeyboardButton("🔹 About the Summit", callback_data="info_summit")],
        [InlineKeyboardButton("📜 My Certificate", callback_data="my_certificate")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "📱 Summit Participant Menu:",
        reply_markup=reply_markup
    )


async def show_certificate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show user certificate"""
    query = update.callback_query
    await query.answer()
    
    user = query.from_user
    user_data = db.get_user(user.id)
    
    if not user_data:
        await query.edit_message_text(
            "You are not registered yet. Use /start to register."
        )
        return
    
    qr_path = user_data['qr_code_path']
    certificate_number = user_data['certificate_number']
    zoom_date = user_data['zoom_date']
    
    date_obj = datetime.strptime(zoom_date, "%Y-%m-%d")
    weekday_en = {
        0: 'Monday',
        1: 'Tuesday',
        2: 'Wednesday',
        3: 'Thursday',
        4: 'Friday'
    }
    formatted_date = date_obj.strftime(f"%d.%m.%Y ({weekday_en[date_obj.weekday()]})")
    
    with open(qr_path, 'rb') as qr_file:
        await query.message.reply_photo(
            photo=qr_file,
            caption=(
                f"🎫 Your certificate number: №{certificate_number}\n"
                f"📅 Zoom meeting date: {formatted_date}\n"
                f"⚠️ To activate the certificate, you must attend the meeting."
            )
        )


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancel conversation"""
    await update.message.reply_text(
        "Registration cancelled. Use /start to begin registration."
    )
    return ConversationHandler.END


def main():
    """Start the bot"""
    # Get token from environment variables
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    
    if not token:
        logger.error("TELEGRAM_BOT_TOKEN not found in environment variables!")
        return
    
    # Create application
    application = Application.builder().token(token).build()
    
    # Configure conversation handler
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            CHOOSING_TYPE: [
                CallbackQueryHandler(participant_type_chosen, pattern="^type_"),
                MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_input)
            ],
            CHOOSING_DATE: [
                CallbackQueryHandler(date_chosen, pattern="^date_")
            ],
            INFO_MENU: [
                CallbackQueryHandler(finish, pattern="^finish$"),
                CallbackQueryHandler(info_menu, pattern="^info_")
            ],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )
    
    application.add_handler(conv_handler)
    application.add_handler(CommandHandler("menu", menu_command))
    application.add_handler(CallbackQueryHandler(show_certificate, pattern="^my_certificate$"))
    
    # Start the bot
    logger.info("Bot started!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()

