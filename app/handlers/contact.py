from aiogram import Router, types
from aiogram.filters import Command

router = Router()

@router.message(Command('contact'))
async def contact_handler(message: types.Message):
    await message.answer("Kontakt")