from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
import json
import html
import logging

# Включите логирование
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO
)

async def handle_web_app_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        # Получаем данные из Mini App
        data = json.loads(update.message.web_app_data.data)
        
        # Форматируем сообщение для отправки
        message_text = f"🧪 <b>Результаты анализа</b>\n\n"
        message_text += f"📊 <b>Тип анализа:</b> {data.get('type', 'Не указан')}\n"
        message_text += f"📅 <b>Время анализа:</b> {data.get('timestamp', 'Не указано')}\n\n"
        
        # Добавляем результаты
        for result in data.get('results', []):
            status_icon = "✅" if result.get('status') == 'normal' else "⚠️" if result.get('status') == 'warning' else "❌"
            message_text += f"{status_icon} <b>{html.escape(result.get('parameter', ''))}:</b> {html.escape(result.get('value', ''))}\n"
            message_text += f"{html.escape(result.get('explanation', ''))}\n\n"
        
        # Отправляем сообщение
        await update.message.reply_text(message_text, parse_mode='HTML')
        
    except Exception as e:
        logging.error(f"Ошибка обработки данных: {e}")
        await update.message.reply_text("❌ Произошла ошибка при обработке результатов")

def main():
    # Создаем Application
    application = Application.builder().token("8522364759:AAFtJn_O8xr82p4sp2P2YpAuekmL5YaU7Q0").build()
    
    # Добавляем обработчик данных из Web App
    application.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, handle_web_app_data))
    
    # Запускаем бота
    application.run_polling()

if __name__ == '__main__':
    main()