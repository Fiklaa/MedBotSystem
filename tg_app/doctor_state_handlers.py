from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
#from typing import Union
import doctor_kb
import doctor_state as s

import sql_app as sql

doctor_state_router = Router()


# ----------------- Запсиь в историю анализов --------------------------
@doctor_state_router.callback_query(F.data == "cb_ins_analysis")
async def insert_analysis(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.set_state(s.Analysis_doctor.id_health_prof)
    await callback.message.answer("Введите ID профиля пациента:")

@doctor_state_router.message(s.Analysis_doctor.id_health_prof)
async def insert_analysis(message: Message, state: FSMContext):

    id_patient = message.text

    await state.update_data(id_health_prof=id_patient)
    tmp = await sql.User_doctor.select_patient(patient_prof_id=id_patient, flag_solo=True)
    name_pat = tmp[0]
    await state.update_data(name=name_pat)
    await state.set_state(s.Analysis_doctor.id_analysis)

    analysis_list = await sql.User_doctor.select_all_analysis()

    await message.answer(f"Выбран пациент: {name_pat}\n"
                         f"Выберите анализ:\n",
                         reply_markup= await doctor_kb.analysis_selection(analysis_list))

@doctor_state_router.callback_query(F.data == "cb_analysis_ins_1")
async def analysis_1(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.update_data(id_analysis=1)
    await state.set_state(s.Analysis_doctor.analysis_summ)
    await callback.message.answer(f"Записано.\n"
                                  f"Напишите краткое содержание:\n")

@doctor_state_router.callback_query(F.data == "cb_analysis_ins_2")
async def analysis_2(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.update_data(id_analysis=2)
    await state.set_state(s.Analysis_doctor.analysis_summ)
    await callback.message.answer(f"Записано.\n"
                                  f"Напишите краткое содержание:\n")

@doctor_state_router.callback_query(F.data == "cb_analysis_ins_3")
async def analysis_3(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.update_data(id_analysis=3)
    await state.set_state(s.Analysis_doctor.analysis_summ)
    await callback.message.answer(f"Записано.\n"
                                  f"Напишите краткое содержание:\n")

@doctor_state_router.callback_query(F.data == "cb_analysis_ins_4")
async def analysis_4(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.update_data(id_analysis=4)
    await state.set_state(s.Analysis_doctor.analysis_summ)
    await callback.message.answer(f"Записано.\n"
                                  f"Напишите краткое содержание:\n")

@doctor_state_router.callback_query(F.data == "cb_analysis_ins_5")
async def analysis_5(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.update_data(id_analysis=5)
    await state.set_state(s.Analysis_doctor.analysis_summ)
    await callback.message.answer(f"Записано.\n"
                                  f"Напишите краткое содержание:\n")

@doctor_state_router.callback_query(F.data == "cb_analysis_ins_6")
async def analysis_6(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.update_data(id_analysis=6)
    await state.set_state(s.Analysis_doctor.analysis_summ)
    await callback.message.answer(f"Записано.\n"
                                  f"Напишите краткое содержание:\n")

@doctor_state_router.callback_query(F.data == "cb_analysis_ins_7")
async def analysis_7(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.update_data(id_analysis=7)
    await state.set_state(s.Analysis_doctor.analysis_summ)
    await callback.message.answer(f"Записано.\n"
                                  f"Напишите краткое содержание:\n")

@doctor_state_router.message(s.Analysis_doctor.analysis_summ)
async def analysis_summ(message: Message, state: FSMContext):

    await state.update_data(analysis_summ=message.text)
    await state.set_state(s.Analysis_doctor.analysis_result)

    await message.answer(f"Записано.\n"
                         f"Напишите результат анализа:\n")

@doctor_state_router.message(s.Analysis_doctor.analysis_result)
async def analysis_summ(message: Message, state: FSMContext):
    await state.update_data(analysis_result=message.text)
    await state.set_state(s.Analysis_doctor.data_check)

    data = await state.get_data()
    await message.answer(f"Проверьте внесённые данные:\n"
                         f"{data["name"]}\n"
                         f"Анализ  - {data["id_analysis"]}\n"
                         f"Описание - {data["analysis_summ"]}\n"
                         f"Результат - {data["analysis_result"]}\n"
                         f"Данные внесены верно? [Да/Нет]")

@doctor_state_router.message(s.Analysis_doctor.data_check)
async def insert_patient_end(message: Message, state: FSMContext):
    await state.update_data(data_check=message.text)
    data = await state.get_data()
    if data["data_check"] == "Да":
        doctor = sql.User_doctor

        await doctor.insert_analysis_history(data["id_health_prof"], data["id_analysis"], data["analysis_summ"], data["analysis_result"])
        await state.clear()
        await message.answer("Данные записаны", reply_markup=doctor_kb.back_menu_doctor)
    elif data["data_check"] == "Нет":
        await state.clear()
        await state.set_state(s.Analysis_doctor.id_health_prof)
        await message.answer("Введите ID профиля пациента:")
    else:
        await message.answer("Неизветсный ответ. Попробуйте ещё раз")
# -------------- Конец записи в истори анализов ----------------

