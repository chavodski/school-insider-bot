import os
import logging
import random
import time
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

COOLDOWN_TIME = 300
START_COOLDOWN_TIME = 900
user_cooldowns = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обробник команди /start"""
    user_id = update.effective_user.id
    current_time = time.time()
    
    if user_id in user_cooldowns and 'start' in user_cooldowns[user_id]:
        time_passed = current_time - user_cooldowns[user_id]['start']
        if time_passed < START_COOLDOWN_TIME:
            return
    
    if user_id not in user_cooldowns:
        user_cooldowns[user_id] = {}
    user_cooldowns[user_id]['start'] = current_time
    
    greetings = [
        "Йоу! 👋 Це бот з інсайдами по всім школам 🏫 Кидай сюди новини через /news або питання через /question 💬",
        "Привіт! 😊 Тут збираю всі інсайди по школам 📚 Є новина? Пиши /news 📰 Є питання? Жми /question ❓",
        "Вітаю! 🤝 Це бот з усіма школьними інсайдами 🎒 Надсилай новини через /news або задавай питання через /question ✨",
        "Уфф! 🙌 Маєш інсайд по школах? 🔥 Кидай через /news. Хочеш щось спитати? Жми /question 💭",
        "Ку! 👀 Збираю тут всі школьні чутки та інсайди 🗣️ /news - для новин, /question - для питань 📝",
        "Дароуу! 😎 Це місце де ділишся школьними інсайдами 💡 Новини через /news, питання через /question, го! 🚀"
    ]
    
    message = random.choice(greetings)
    await update.message.reply_text(message)
    context.user_data.clear()

async def news_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обробник команди /news"""
    user_id = update.effective_user.id
    current_time = time.time()
    
    if user_id in user_cooldowns and 'news' in user_cooldowns[user_id]:
        time_passed = current_time - user_cooldowns[user_id]['news']
        if time_passed < COOLDOWN_TIME:
            return
    
    if user_id not in user_cooldowns:
        user_cooldowns[user_id] = {}
    user_cooldowns[user_id]['news'] = current_time
    
    responses = [
        "Окей, слухаю! 👂✨\n\nКидай свою новину, напиши все одним повідомленням 📝 Чекаю на сочний інсайд! 🔥",
        "Го, давай! 📰🚀\n\nПиши шо там у тебе, я передам далі 💪 Цікавлять всі деталі! 👀",
        "Ну давай, пкажи! ✍️😊\n\nПиши все як є, одним повідомленням 📨 Готовий слухати твій інсайд 🎧",
        "Оу, інсайд? Супер! 🔥💯\n\nНадсилай текстом зараз, передам куди треба ✅ Чекаю! ⏳",
        "Є що розповісти? Класно! 😎👍\n\nДавай пиши все що знаєш 📲 одне повідомлення і я все зроблю 🙌",
        "Ок, готовий приймати! 📝✨\n\nПросто напиши наступним повідомленням і все 💬 Цікаво що там у тебе) 🤔"
    ]
    
    message = random.choice(responses)
    await update.message.reply_text(message)
    context.user_data['waiting_for'] = 'news'

async def question_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обробник команди /question"""
    user_id = update.effective_user.id
    current_time = time.time()
    
    if user_id in user_cooldowns and 'question' in user_cooldowns[user_id]:
        time_passed = current_time - user_cooldowns[user_id]['question']
        if time_passed < COOLDOWN_TIME:
            return
    
    if user_id not in user_cooldowns:
        user_cooldowns[user_id] = {}
    user_cooldowns[user_id]['question'] = current_time
    
    responses = [
        "Питай давай! 🤔💬\n\nПиши зараз своє питання ✍️ передам кому треба 📨 Чекаю) ⏳",
        "Слухаю, що там? 💭👂\n\nДавай своє питання наступним повідомленням 📝 я все передам ✅",
        "Ну го, питай! ❓🚀\n\nНапиши зараз 💬 я скину далі 📲 Цікаво що хочеш знати 🧐",
        "Окей, я уважний 👂😊\n\nДавай своє питання текстом 📝 передам кому треба ✉️ Пиши! ✍️",
        "Є питання? Давай сюди! 💬🙌\n\nПросто напиши зараз і все 📲 я передам 💯 Чекаю ⏰",
        "Ну що там у тебе? 🧐💭\n\nПиши питання наступним повідомленням ✍️ розберуся з ним 🔍"
    ]
    
    message = random.choice(responses)
    await update.message.reply_text(message)
    context.user_data['waiting_for'] = 'question'

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обробник текстових повідомлень"""
    waiting_for = context.user_data.get('waiting_for')
    
    if waiting_for == 'news':
        thanks_messages = [
            "Дякую, прийнято! 🔥✅\n\nГляну на це протягом 24 годин ⏰ Якщо норм, викину в канал! 📢💯",
            "Кайф, дякую за інсайд! 👍🙏\n\nРозгляну за добу 📅 Якщо тема, опублікую обов'язково 📰✨",
            "Окей, записав! ✍️📝\n\nПротягом доби перевірю 🔍 Якщо все ок, буде на каналі 📣🚀",
            "Дякую, класно! 😎🔥\n\nГляну за 24 години ⌛ Якщо зайде, запущу в світ) 🌍💪",
            "Прийняв, дяк! 📢😊\n\nРозберуся з цим за добу 📆 Якщо підходить, викладу 📲✅",
            "Супер, дякую! 🙏💚\n\nЗа добу все перевірю 👀 Якщо тема файна, буде опубліковано 📰🎉"
        ]
        
        message = random.choice(thanks_messages)
        await update.message.reply_text(message)
        context.user_data.clear()
        
        logger.info(f"Отримано новину від {update.effective_user.username or update.effective_user.id}: {update.message.text}")
        
    elif waiting_for == 'question':
        response_messages = [
            "Записав питання! 📝✅\n\nЯкщо воно норм, з тобою зв'яжуться 📞 Чекай! ⏳",
            "Окей, прийнято! 💬👍\n\nЯкщо питання адекватне, дам знати відповідь 📲 Очікуй) ⏰",
            "Дякую! 👌🙏\n\nЯкщо має сенс, то з тобою скоро виходитимуть на зв'язок 📞✨",
            "Зрозумів питання! 🧐📝\n\nЯкщо воно нормальне, дам відповідь пізніше 💬 Тримайся! 💪",
            "Прийняв! ✅😊\n\nЯкщо питання окей, скоро відпишуся 📨 Чекай на зв'язок 📲",
            "Дяк за питання! 💭🙌\n\nЯкщо адекватне, з тобою зв'яжуться найближчим часом ⏰📞"
        ]
        
        message = random.choice(response_messages)
        await update.message.reply_text(message)
        context.user_data.clear()
        
        logger.info(f"Отримано питання від {update.effective_user.username or update.effective_user.id}: {update.message.text}")
        
    else:
        default_messages = [
            "Йоу! 👋 Використовуй /news для новин 📰 або /question для питань ❓😊",
            "Ку! 🙌 /news - кинути інсайд 🔥 /question - задати питання 💬",
            "Дароууу! 😎 Хочеш поділитись новиною? Тицяй /news 📝 Є питання? Жми /question 💭",
            "Шолом! 👀 Новини через /news 📢 питання через /question ❓ го! 🚀",
            "Що там? 🤔 Для новин - /news 📰 для питань - /question 💬 ✌️"
        ]
        
        message = random.choice(default_messages)
        await update.message.reply_text(message)

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обробник помилок"""
    logger.error(f"Update {update} caused error {context.error}")

def main():
    """Запуск бота"""
    bot_token = os.getenv('BOT_TOKEN')
    
    if not bot_token:
        print("❌ Помилка: BOT_TOKEN не знайдено!")
        print("📝 Будь ласка, встановіть токен бота через змінну оточення BOT_TOKEN")
        print("   Отримати токен можна у @BotFather в Telegram")
        return
    
    print("🤖 Налаштування бота...")
    
    bot_app = Application.builder().token(bot_token).build()
    
    bot_app.add_handler(CommandHandler("start", start))
    bot_app.add_handler(CommandHandler("news", news_command))
    bot_app.add_handler(CommandHandler("question", question_command))
    bot_app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    bot_app.add_error_handler(error_handler)
    
    webhook_url = os.getenv('REPLIT_DEPLOYMENT_URL')
    
    if webhook_url:
        webhook_url = f"{webhook_url}/webhook"
        print(f"✅ Використовується deployment URL")
    else:
        webhook_domain = os.getenv('REPLIT_DEV_DOMAIN')
        if not webhook_domain:
            repl_slug = os.getenv('REPL_SLUG')
            repl_owner = os.getenv('REPL_OWNER')
            if repl_slug and repl_owner:
                webhook_domain = f"{repl_slug}.{repl_owner}.repl.co"
        
        if not webhook_domain:
            print("❌ Помилка: не вдалося визначити домен для webhook!")
            print("REPLIT_DEPLOYMENT_URL або REPLIT_DEV_DOMAIN не знайдено")
            print("Бот не може працювати без webhook URL")
            return
        
        webhook_url = f"https://{webhook_domain}/webhook"
    print(f"✅ Webhook URL: {webhook_url}")
    print("✅ Бот готовий до роботи!")
    print("🌐 Запуск webhook сервера на порту 5000...")
    
    bot_app.run_webhook(
        listen="0.0.0.0",
        port=5000,
        url_path="webhook",
        webhook_url=webhook_url
    )

if __name__ == '__main__':
    main()
