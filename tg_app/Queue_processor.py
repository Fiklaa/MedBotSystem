import asyncio
from datetime import datetime
from aiogram import Bot
from contextlib import asynccontextmanager
import logging
import sql_app as sql
from shared.file_queue import FileQueue
import doctor_kb
import patient_kb

doctor_queue_trigger = FileQueue(queue_name="doctor_trigger")
doctor_apply_med = FileQueue(queue_name="doctor_apply_med")

class QueueProcessor_bots_doctor:
    def __init__(self, bot: Bot, interval=5):
        self.bot = bot
        self.interval = interval
        self.is_running = False

    async def start(self):
        """Запуск обработчика очереди"""
        self.is_running = True
        while self.is_running:
            try:
                await self.process_queue()
            except Exception as e:
                logging.error(f"Error processing queue: {e}")

            await asyncio.sleep(self.interval)

    async def process_queue(self):
        """Обработка сообщений из очереди"""

        msgs = await sql.User_doctor.select_message_queue()


        if msgs:
            for med_q in msgs:
                data = await doctor_queue_trigger.get()

                names = await sql.User_doctor.select_names(data["chat_id"])
                print(f"    {names=}")

                disease_names = await sql.User_doctor.select_disease_names(data["predicted_disease"])
                print(f"    {disease_names=}")

                res_dis = await sql.User_doctor.select_disease_names([data["result_disease"]])
                print(f"    {res_dis=}")

                med_names = await sql.User_doctor.select_med_names(data["medicaments"])
                print(f"    {med_names=}")

                contr_names = await sql.User_doctor.select_contr_names(data["contrad"])
                print(f"    {contr_names=}")

                alerg_names = await sql.User_doctor.select_alerg_names(data["alergs"])
                print(f"    {alerg_names=}")

                pre_res_med = await sql.User_doctor.select_med_names(data["pre_result_med"])
                print(f"    {pre_res_med=}")

                res_med = await sql.User_doctor.select_med_names(data["result_medication"])
                print(f"    {res_med=}")


                text_note = (f"!Пришёл новый запрос от СПЛ!\n\n"
                             f"Пациент - {names[0][0]} {names[0][1]}\n"
                             f"Список возможных болезней:\n"
                             + "\n".join(map(lambda x: f"{x[0]} ({x[1]}%)", zip(disease_names, data["disease_procent"]))) + "\n\n"
                             f"\nКонечный диагноз - {res_dis[0]}\n"
                             f"\nСписок возможных лекарств:\n"
                             + "\n".join(map(lambda x: f"{x[0]} - {x[1]}", med_names)) + "\n\n"
                             f"\nСписок противопоказаний пациента:\n"
                             + "\n".join(map(lambda x: str(x[0]), contr_names)) + "\n\n"
                             f"\nСписок аллергий пациента:\n"
                             + "\n".join(map(lambda x: str(x[0]), alerg_names)) + "\n\n"
                             f"\nСписок подходящих лекарств:\n"
                             + "\n".join(map(lambda x: f"{x[0]} - {x[1]}", pre_res_med)) + "\n\n"
                             f"\nИтоговое выбранное лекарство:\n"
                             + "\n".join(map(lambda x: f"{x[0]} - {x[1]}", res_med)) + "\n\n"
                             )

                print(text_note)


                apply_data = {
                    "patient_id":data["chat_id"],
                    "id_disease":data["result_disease"],
                    "disease_name":res_dis[0],
                    "id_medicament":data["result_medication"][0],
                    "medicament_name": res_med[0][0]
                }


                filename = await doctor_apply_med.put(apply_data)
                print(f" Показатели здоровья записаны в файл: {filename}")
                await self.bot.send_message(chat_id=860941922, text=text_note, reply_markup=doctor_kb.menu_SPL)

                await sql.User_doctor.update_msg(med_q.id_message)

    def stop(self):
        self.is_running = False

class QueueProcessor_bots_patient:
    def __init__(self, bot: Bot, interval=5):
        self.bot = bot
        self.interval = interval
        self.is_running = False

    async def start(self):
        """Запуск обработчика очереди"""
        self.is_running = True
        while self.is_running:
            try:
                await self.process_queue()
            except Exception as e:
                logging.error(f"Error processing queue: {e}")

            await asyncio.sleep(self.interval)

    async def process_queue(self):
        """Обработка сообщений из очереди"""

        msgs = await sql.User_patient.select_message_queue()


        if msgs:
            for med_q in msgs:

                chat_pat_id_lol = await sql.User_patient.sel_chat(med_q.health_prof_id)

                text_note = (f"Пришло уведомление от Системы подбора лекарств!\n"
                             f"Доктор утвердил Ваше лечение.\n"
                             f"Вы можете проверить по кнопке ниже:")

                await self.bot.send_message(chat_id=chat_pat_id_lol[0], text=text_note, reply_markup=patient_kb.SPL_select_after_note)

                await sql.User_patient.update_msg(med_q.id_message)

    def stop(self):
        self.is_running = False