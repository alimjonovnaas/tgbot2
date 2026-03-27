from aiogram import Router, types
from aiogram.filters import Command

router = Router()

@router.message(Command('info'))
async def info_handler(message: types.Message):
    await message.answer("Ma'lumot")