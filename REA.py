print("бот запущен и работает")

import asyncio
import logging
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

# Вставьте сюда токен из @BotFather
TOKEN = "8672360446:AAGem3ivTeN0CsyNOLFL5YcMCx_iC9JKt0c"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Главное меню
def main_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🛒 Каталог товаров", callback_data="catalog"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🤝 Гарант / Сделки", callback_data="guarantor"
                ),
                InlineKeyboardButton(
                    text="📞 Поддержка", callback_data="support"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="📢 Наш Канал", url="https://t.me/REAChannels"
                )
            ],
        ]
    )
    return keyboard


# Меню каталога игр
def catalog_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⭐ Brawl Stars", callback_data="game_bs"
                ),
                InlineKeyboardButton(
                    text="🔫 PUBG Mobile", callback_data="game_pubg"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🧱 Roblox", callback_data="game_roblox"
                ),
                InlineKeyboardButton(
                    text="🎯 CS:GO / CS2", callback_data="game_cs"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="⛏️ Minecraft", callback_data="game_mc"
                )
            ],
            [InlineKeyboardButton(text="⬅️ Назад", callback_data="main_menu")],
        ]
    )
    return keyboard


@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        f"👋 Добро пожаловать в бот REA CHANNELS!\n\n"
        f"Здесь вы можете приобрести игровые аккаунты, каналы и услуги по лучшим ценам.",
        parse_mode="Markdown",
        reply_markup=main_keyboard(),
    )


@dp.callback_query(F.data == "main_menu")
async def back_to_main(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "👋 Главное меню REA CHANNELS:",
        parse_mode="Markdown",
        reply_markup=main_keyboard(),
    )


@dp.callback_query(F.data == "catalog")
async def show_catalog(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "Выберите категорию или игру:", reply_markup=catalog_keyboard()
    )


@dp.callback_query(F.data == "support")
async def show_support(callback: types.CallbackQuery):
    await callback.message.edit_text(
        " По вопросам покупки и сотрудничества пишите администратору: @kzZzkxm",
        reply_markup=InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="⬅️ Назад", callback_data="main_menu"
                    )
                ]
            ]
        ),
    )


async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
    import asyncio
import logging
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton

# Токен твоего бота
BOT_TOKEN = "8672360446:AAGem3ivTeN0CsyNOLFL5YcMCx_iC9JKt0c"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# -------------------------------------------------------------------
# КЛАВИАТУРЫ
# -------------------------------------------------------------------

# Главное меню (Reply-клавиатура)
main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Бравл Старс (BS)"), KeyboardButton(text="Оплата")],
        [KeyboardButton(text="Отзывы")]
    ],
    resize_keyboard=True
)

# Inline-кнопка для отзывов (если нужно ссылкой)
reviews_inline_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Читать отзывы 💬", url="https://t.me/your_reviews_channel")]
    ]
)

# -------------------------------------------------------------------
# ОБРАБОТЧИКИ (HANDLERS)
# -------------------------------------------------------------------

# /start — Команда запуска
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Добро пожаловать в REA SHOP! 🛒\nВыбери нужный раздел в меню ниже:",
        reply_markup=main_keyboard,
        parse_mode="Markdown"
    )

# 1. Раздел Оплата
@dp.message(F.text.lower() == "оплата")
async def process_payment(message: types.Message):
    await message.answer(
        "💳 Реквизиты для оплаты:\n\n"
        "Карта: 4073 4200 2941 8989\n\n"
        "После перевода отправьте чек администратору.",
        parse_mode="Markdown"
    )

# 2. Раздел Отзывы
@dp.message(F.text.lower() == "отзывы")
async def process_reviews(message: types.Message):
    await message.answer(
        "⭐️ Отзывы наших клиентов:\n\n"
        "Вы можете ознакомиться с отзывами или оставить свой по кнопке ниже:",
        reply_markup=reviews_inline_kb
    )

# 3. Фикс кнопки "Бравл Старс" (BS)
@dp.message(F.text.contains("Бравл") | F.text.contains("BS") | (F.text == "Бравл Старс (BS)"))
async def process_bs_button(message: types.Message):
    await message.answer(
        "🎮 Раздел Brawl Stars в REA SHOP\n\n"
        "Здесь вы можете приобрести гемы, бравл пасс и аккаунты."
    )

# -------------------------------------------------------------------
# ЗАПУСК
# -------------------------------------------------------------------
async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())