import telebot
import json
import random
from telebot import types

TOKEN = '8537911114:AAGr4bToQDQAdnneOXbljmXMLUaeCLnmu7Q'
bot = telebot.TeleBot(TOKEN)

# База данных акций (35 компаний)
stocks = {
    "Apple": {"price": 185, "emoji": "🍎", "change": 0, "sector": "Технологии"},
    "Tesla": {"price": 245, "emoji": "🚗", "change": 0, "sector": "Авто"},
    "Google": {"price": 145, "emoji": "🔍", "change": 0, "sector": "Технологии"},
    "Amazon": {"price": 178, "emoji": "📦", "change": 0, "sector": "Ритейл"},
    "Microsoft": {"price": 420, "emoji": "💻", "change": 0, "sector": "Технологии"},
    "Meta": {"price": 485, "emoji": "👥", "change": 0, "sector": "Соцсети"},
    "Netflix": {"price": 620, "emoji": "🎬", "change": 0, "sector": "Развлечения"},
    "Nvidia": {"price": 950, "emoji": "🎮", "change": 0, "sector": "Технологии"},
    "Samsung": {"price": 75, "emoji": "📱", "change": 0, "sector": "Технологии"},
    "Sony": {"price": 85, "emoji": "🎯", "change": 0, "sector": "Развлечения"},
    "Toyota": {"price": 245, "emoji": "🚙", "change": 0, "sector": "Авто"},
    "Coca-Cola": {"price": 60, "emoji": "🥤", "change": 0, "sector": "Напитки"},
    "McDonalds": {"price": 295, "emoji": "🍔", "change": 0, "sector": "Фастфуд"},
    "Nike": {"price": 110, "emoji": "👟", "change": 0, "sector": "Одежда"},
    "Adidas": {"price": 95, "emoji": "⚽", "change": 0, "sector": "Одежда"},
    "Starbucks": {"price": 105, "emoji": "☕", "change": 0, "sector": "Рестораны"},
    "Intel": {"price": 44, "emoji": "⚡", "change": 0, "sector": "Технологии"},
    "AMD": {"price": 180, "emoji": "💾", "change": 0, "sector": "Технологии"},
    "Boeing": {"price": 210, "emoji": "✈️", "change": 0, "sector": "Авиация"},
    "SpaceX": {"price": 1500, "emoji": "🚀", "change": 0, "sector": "Космос"},
    "Disney": {"price": 95, "emoji": "🏰", "change": 0, "sector": "Развлечения"},
    "Spotify": {"price": 300, "emoji": "🎵", "change": 0, "sector": "Музыка"},
    "Uber": {"price": 75, "emoji": "🚕", "change": 0, "sector": "Транспорт"},
    "Airbnb": {"price": 150, "emoji": "🏠", "change": 0, "sector": "Туризм"},
    "Twitter": {"price": 53, "emoji": "🐦", "change": 0, "sector": "Соцсети"},
    "TikTok": {"price": 85, "emoji": "🎭", "change": 0, "sector": "Соцсети"},
    "Alibaba": {"price": 85, "emoji": "🛒", "change": 0, "sector": "Ритейл"},
    "Tencent": {"price": 45, "emoji": "🎮", "change": 0, "sector": "Технологии"},
    "Sber": {"price": 300, "emoji": "🏦", "change": 0, "sector": "Финансы"},
    "Gazprom": {"price": 180, "emoji": "⛽", "change": 0, "sector": "Энергетика"},
    "Lukoil": {"price": 7500, "emoji": "🛢️", "change": 0, "sector": "Энергетика"},
    "Yandex": {"price": 4200, "emoji": "🌐", "change": 0, "sector": "Технологии"},
    "VK": {"price": 650, "emoji": "🔵", "change": 0, "sector": "Соцсети"},
    "OZON": {"price": 3200, "emoji": "📭", "change": 0, "sector": "Ритейл"}
}

# Хранилище пользователей
users = {}

def update_stock_prices():
    """Обновляет цены акций случайным образом"""
    for stock in stocks.values():
        change_percent = random.uniform(-5, 5)
        stock["change"] = change_percent
        stock["price"] = max(1, stock["price"] * (1 + change_percent / 100))

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.chat.id
    
    # Инициализируем пользователя
    if user_id not in users:
        users[user_id] = {
            'balance': 10000,
            'portfolio': {},
            'total_value': 10000
        }
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("📊 Мой портфель")
    btn2 = types.KeyboardButton("📈 Все акции")
    btn3 = types.KeyboardButton("💰 Баланс")
    btn4 = types.KeyboardButton("🔄 Обновить цены")
    markup.add(btn1, btn2, btn3, btn4)
    
    welcome_text = f"""
🏦 *Добро пожаловать на биржу!*

💼 *Начальный капитал:* 10,000 ₽
📈 *Доступно акций:* {len(stocks)} компаний

*Команды:*
📊 Мой портфель - твои инвестиции
📈 Все акции - список компаний  
💰 Баланс - твои деньги
🔄 Обновить цены - новые котировки

*Секторы:*
💻 Технологии, 🚗 Авто, 🎬 Развлечения
🏦 Финансы, ⛽ Энергетика, 🛒 Ритейл
    """
    
    bot.send_message(user_id, welcome_text, reply_markup=markup, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "📊 Мой портфель")
def show_portfolio(message):
    user_id = message.chat.id
    user = users.get(user_id, {})
    
    if not user.get('portfolio'):
        bot.send_message(user_id, "📭 Твой портфель пуст!\n\nИспользуй '📈 Все акции' чтобы начать инвестировать!")
        return
    
    portfolio_text = "💼 *Твой инвестиционный портфель:*\n\n"
    total_invested = 0
    total_current = 0
    
    for stock_name, quantity in user['portfolio'].items():
        stock = stocks[stock_name]
        invested = quantity * stock['price']
        total_invested += invested
        total_current += invested
        
        portfolio_text += f"{stock['emoji']} *{stock_name}*\n"
        portfolio_text += f"Количество: {quantity} акций\n"
        portfolio_text += f"Текущая цена: {stock['price']:.2f} ₽\n"
        portfolio_text += f"Общая стоимость: {invested:.2f} ₽\n"
        
        if stock['change'] > 0:
            portfolio_text += f"Изменение: 📈 +{stock['change']:.1f}%\n"
        else:
            portfolio_text += f"Изменение: 📉 {stock['change']:.1f}%\n"
        
        portfolio_text += "\n"
    
    profit = total_current - total_invested
    profit_percent = (profit / total_invested * 100) if total_invested > 0 else 0
    
    portfolio_text += f"💵 *Итого:*\n"
    portfolio_text += f"💰 Баланс: {user['balance']:.2f} ₽\n"
    portfolio_text += f"📈 В акциях: {total_current:.2f} ₽\n"
    portfolio_text += f"🏆 Общая сумма: {user['balance'] + total_current:.2f} ₽\n"
    
    if profit > 0:
        portfolio_text += f"🎯 Прибыль: 📈 +{profit:.2f} ₽ (+{profit_percent:.1f}%)"
    else:
        portfolio_text += f"🎯 Прибыль: 📉 {profit:.2f} ₽ ({profit_percent:.1f}%)"
    
    bot.send_message(user_id, portfolio_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "📈 Все акции")
def show_all_stocks(message):
    user_id = message.chat.id
    
    # Обновляем цены при каждом просмотре
    update_stock_prices()
    
    # Группируем по секторам
    sectors = {}
    for name, stock in stocks.items():
        sector = stock['sector']
        if sector not in sectors:
            sectors[sector] = []
        sectors[sector].append((name, stock))
    
    for sector, sector_stocks in sectors.items():
        stocks_text = f"*{sector}:*\n"
        
        for name, stock in sector_stocks:
            stocks_text += f"{stock['emoji']} *{name}*\n"
            stocks_text += f"Цена: {stock['price']:.2f} ₽\n"
            
            if stock['change'] > 0:
                stocks_text += f"Изменение: 📈 +{stock['change']:.1f}%\n"
            else:
                stocks_text += f"Изменение: 📉 {stock['change']:.1f}%\n"
            
            # Кнопки для покупки
            markup = types.InlineKeyboardMarkup()
            buy_btn = types.InlineKeyboardButton(f"💰 Купить {name}", callback_data=f"buy_{name}")
            markup.add(buy_btn)
            
            stocks_text += "\n"
            bot.send_message(user_id, stocks_text, reply_markup=markup, parse_mode='Markdown')
            stocks_text = ""

@bot.message_handler(func=lambda message: message.text == "💰 Баланс")
def show_balance(message):
    user_id = message.chat.id
    user = users.get(user_id, {})
    
    balance_text = f"""
💳 *Твой финансовый отчет:*

💰 *Наличные:* {user.get('balance', 0):.2f} ₽

💼 *В инвестициях:*
"""
    
    portfolio_value = 0
    for stock_name, quantity in user.get('portfolio', {}).items():
        stock_price = stocks[stock_name]['price']
        value = quantity * stock_price
        portfolio_value += value
        balance_text += f"{stocks[stock_name]['emoji']} {stock_name}: {value:.2f} ₽\n"
    
    total = user.get('balance', 0) + portfolio_value
    balance_text += f"\n🏆 *Общий капитал:* {total:.2f} ₽"
    
    bot.send_message(user_id, balance_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "🔄 Обновить цены")
def update_prices(message):
    user_id = message.chat.id
    update_stock_prices()
    
    # Находим самые растущие и падающие акции
    top_gainers = sorted(stocks.items(), key=lambda x: x[1]['change'], reverse=True)[:3]
    top_losers = sorted(stocks.items(), key=lambda x: x[1]['change'])[:3]
    
    update_text = "🔄 *Котировки обновлены!*\n\n"
    
    update_text += "📈 *Топ роста:*\n"
    for name, stock in top_gainers:
        update_text += f"{stock['emoji']} {name}: +{stock['change']:.1f}%\n"
    
    update_text += "\n📉 *Топ падения:*\n"
    for name, stock in top_losers:
        update_text += f"{stock['emoji']} {name}: {stock['change']:.1f}%\n"
    
    bot.send_message(user_id, update_text, parse_mode='Markdown')

@bot.callback_query_handler(func=lambda call: call.data.startswith('buy_'))
def handle_buy(call):
    user_id = call.message.chat.id
    stock_name = call.data.split('_')[1]
    stock = stocks[stock_name]
    
    user = users.get(user_id)
    if not user:
        bot.answer_callback_query(call.id, "Сначала нажми /start")
        return
    
    # Простая покупка 1 акции
    if user['balance'] >= stock['price']:
        user['balance'] -= stock['price']
        if stock_name not in user['portfolio']:
            user['portfolio'][stock_name] = 0
        user['portfolio'][stock_name] += 1
        
        bot.answer_callback_query(call.id, f"✅ Куплена 1 акция {stock_name}!")
        bot.send_message(user_id, f"🎉 Ты купил 1 акцию {stock['emoji']} *{stock_name}* за {stock['price']:.2f} ₽\n\n💰 Остаток: {user['balance']:.2f} ₽", parse_mode='Markdown')
    else:
        bot.answer_callback_query(call.id, "❌ Недостаточно средств!")

if __name__ == "__main__":
    print("🤖 Бот биржи акций запущен!")
    print("💼 Компаний в базе:", len(stocks))
    print("📈 Секторы:", len(set(stock['sector'] for stock in stocks.values())))
    bot.polling(none_stop=True)
  
