import telebot
import openai
import os

# ========== CONFIG ==========

BOT_TOKEN = "8049499534:AAEfdAd05fFnjphdsRcU39asOGcamSvMVKg"            # BotFather token
OPENAI_API_KEY = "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"      # OpenAI API key ($5 free credits)
OWNER_ID = 6182561592                          # Your numeric Telegram ID
CHANNEL_USERNAME = "@botx_updates1"     # Updates channel
BINANCE_PAY_ID = "1011581500"       
TRUST_WALLET_ADDRESS = "TPZWjEsRy2TJKyn192zK9vrSqUfVdzCkdp"

# Free/Premium limits
FREE_MAX_IMAGES = 3
FREE_MAX_TOKENS = 250
PREMIUM_MONTHLY_PRICE = 4.99
PREMIUM_3MONTH_PRICE = 12.99
PREMIUM_6MONTH_PRICE = 23.99

# =============================

bot = telebot.TeleBot(BOT_TOKEN)
openai.api_key = OPENAI_API_KEY

# --- Check if user is in updates channel ---
def is_subscribed(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status != 'left'
    except:
        return False

# --- Start command ---
@bot.message_handler(commands=["start"])
def start(message):
    user_id = message.from_user.id

    # Step 1: Intro
    intro_text = (
        "🤖 Welcome to AI Master Hub!\n\n"
        "This bot can:\n"
        "- Create AI-generated images\n"
        "- Convert text\n"
        "- Answer your questions\n"
        "\nFree users have limits, Premium users get full access.\n"
    )
    bot.send_message(user_id, intro_text)

    # Step 2: Check subscription
    if not is_subscribed(user_id):
        bot.send_message(
            user_id,
            f"⚠️ You must join our updates channel first to use the bot:\n{CHANNEL_USERNAME}"
        )
        return

    # Step 3: Show menu
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("Free Version", "Premium Version")
    bot.send_message(user_id, "✅ Verified! Choose an option below:", reply_markup=markup)

# --- Handle Free / Premium ---
@bot.message_handler(func=lambda m: True)
def menu(message):
    user_id = message.from_user.id
    text = message.text.lower()

    if text == "free version":
        bot.send_message(user_id, f"Free version selected! You can generate up to {FREE_MAX_IMAGES} images and {FREE_MAX_TOKENS} tokens per request.")
    elif text == "premium version":
        bot.send_message(
            user_id,
            f"Premium Access Options:\n"
            f"1️⃣ 1 Month - ${PREMIUM_MONTHLY_PRICE}\n"
            f"2️⃣ 3 Months - ${PREMIUM_3MONTH_PRICE}\n"
            f"3️⃣ 6 Months - ${PREMIUM_6MONTH_PRICE}\n"
            f"\nPay via Binance or Trust Wallet."
        )
    else:
        # AI processing
        try:
            if user_id == OWNER_ID:
                max_tokens = 500
            else:
                max_tokens = FREE_MAX_TOKENS

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role":"user","content":message.text}],
                max_tokens=max_tokens,
                temperature=0.7
            )
            reply = response.choices[0].message.content
            bot.send_message(user_id, reply)

        except Exception as e:
            bot.send_message(user_id, f"❌ AI Error:\n{str(e)}")

# --- Run the bot ---
bot.infinity_polling()