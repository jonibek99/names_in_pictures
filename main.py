from telegram.ext import (
    Updater,
    CallbackContext,
    CommandHandler,
    MessageHandler,
    Filters,
    CallbackQueryHandler,
)
from telegram import Update,InlineKeyboardMarkup,InlineKeyboardButton,ReplyKeyboardMarkup,KeyboardButton
from dotenv import load_dotenv
from tinydb import TinyDB,Query
import json
import os
from PIL import Image,ImageDraw,ImageFont
load_dotenv()
token = os.getenv("token")

updater = Updater(token=token)
dispatcher = updater.dispatcher

user_info=TinyDB('user_name.json')
def send_name_image(chat_id, bot, name):
    img = Image.new("RGB", (500, 200), color="silver")
    draw = ImageDraw.Draw(img)

    font_path = "/System/Library/Fonts/Supplemental/Arial.ttf"
    font = ImageFont.truetype(font_path, 48)


    bbox = draw.textbbox((0, 0), name, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = (img.width - text_width) / 2
    y = (img.height - text_height) / 2

    draw.text((x, y), name, font=font, fill="black")

    file_path = f"{chat_id}_name.png"
    img.save(file_path)


    bot.send_photo(chat_id=chat_id, photo=open(file_path, "rb"))


    os.remove(file_path)
def start(update: Update, context: CallbackContext):
    chat_id = update.message.chat_id
    bot = context.bot
  
    bot.send_message(
        chat_id=chat_id,
        text=f"@ {update.effective_user.username or update.effective_user.first_name} Welcome to my bot",
    )
def mesage_handler(update:Update,context:CallbackContext):
    chat_id = update.message.chat_id
    name = update.message.text.strip().lower().capitalize()
    bot = context.bot

    send_name_image(chat_id, bot, f"♥️♥️♥️{ name}♥️♥️♥️")
    if not user_info.search(Query().chat_id == chat_id):
        user_info.insert({
        'chat_id': chat_id,
        'username': update.effective_user.username,
        'first_name': update.effective_user.first_name,
        'last_name': update.effective_user.last_name,
        'text':name
        })
    update.message.reply_text(f"siz yozdingiz ♥️♥️♥️{ name}♥️♥️♥️")

dispatcher.add_handler(CommandHandler("start", start))
dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, mesage_handler))


updater.start_polling()
updater.idle()







