import logging
import asyncio

from config import TOKEN_ORG_ADMIN, TOKEN_ORG_PATIENT, TOKEN_ORG_DOCTOR
from Queue_processor import QueueProcessor_bots_doctor, QueueProcessor_bots_patient


from admin_handlers import admin_router
from admin_state_handlers import admin_state_router

from patient_handlers import patient_router
from patient_alerg_contr_handlers import patient_alerg_contr_router

from doctor_handlers import doctor_router
from doctor_state_handlers import doctor_state_router

from aiogram import Bot, Dispatcher

TOKENS: list[str] = [TOKEN_ORG_ADMIN, TOKEN_ORG_PATIENT, TOKEN_ORG_DOCTOR]

admin_routers_list = [admin_router, admin_state_router]
patient_routers_list = [patient_router, patient_alerg_contr_router]
doctor_routers_list = [doctor_router, doctor_state_router]

routers_list = [admin_routers_list, patient_routers_list, doctor_routers_list]

# bot_admin = Bot(token=TOKEN_ADMIN)
# bot_patient = Bot(token=TOKEN_PATIENT)
#
# disp_admin = Dispatcher()
# disp_patient = Dispatcher()

async def start_bot_with_queue(token_new: str, routers: list):
    bot = Bot(token=token_new)
    disp = Dispatcher()
    disp.include_routers(*routers)

    if token_new[0:3] == "842":
        queue_processor = QueueProcessor_bots_doctor(bot, interval=30)
        processor_task = asyncio.create_task(queue_processor.start())

        await bot.delete_webhook(drop_pending_updates=True)
        await disp.start_polling(bot)

        queue_processor.stop()
        await processor_task
    elif token_new[0:3] == "845":
        queue_processor = QueueProcessor_bots_patient(bot, interval=30)
        processor_task = asyncio.create_task(queue_processor.start())

        await bot.delete_webhook(drop_pending_updates=True)
        await disp.start_polling(bot)

        queue_processor.stop()
        await processor_task
    else:
        await bot.delete_webhook(drop_pending_updates=True)
        await disp.start_polling(bot)


async def start_bot(token_new: str, routers: list):
    bot = Bot(token=token_new)

    disp = Dispatcher()

    disp.include_routers(*routers)


    await bot.delete_webhook(drop_pending_updates=True)
    await disp.start_polling(bot)

async def main():
    tasks = []

    for config in zip(TOKENS, routers_list):
        task = asyncio.create_task(start_bot_with_queue(config[0], config[1]))
        tasks.append(task)

    try:
        await asyncio.gather(*tasks)
    except KeyboardInterrupt:
        print("Остановка...")
        for task in tasks:
            task.cancel()

        await asyncio.gather(*tasks, return_exceptions=True)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exit")
