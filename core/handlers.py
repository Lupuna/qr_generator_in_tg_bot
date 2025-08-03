from io import BytesIO

import qrcode
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, BufferedInputFile

router = Router()


@router.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("Привет! Отправь мне ссылку, и я сгенерирую QR-код.")


@router.message(F.text)
async def handle_link(message: Message):
    link = message.text.strip()
    if not link.startswith("http"):
        await message.answer("Пожалуйста, отправь корректную ссылку, начинающуюся с http или https.")
        return

    qr_img = qrcode.make(link)
    image_bytes = BytesIO()
    qr_img.save(image_bytes, format='PNG')
    image_bytes.seek(0)

    input_file = BufferedInputFile(image_bytes.read(), filename="qr.png")
    await message.answer_photo(input_file)