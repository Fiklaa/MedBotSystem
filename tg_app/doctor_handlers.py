from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
#from typing import Union
import doctor_kb
import doctor_state as s

import sql_app as sql
from shared.file_queue import FileQueue

doctor_router = Router()

doctor_apply_med = FileQueue(queue_name="doctor_apply_med")


@doctor_router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(f"Привет доктор {message.from_user.first_name if message.from_user.first_name else ""} "
                         f"{message.from_user.last_name if message.from_user.last_name else ""}!\n"
                         f"/main_menu - главное меню",
                         reply_markup=doctor_kb.main_menu_doctor)

@doctor_router.message(Command("main_menu"))
async def main_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(text="--Главное меню--\n"
                              "Выберите опцию из функций ниже:\n", reply_markup=doctor_kb.main_menu_doctor)

@doctor_router.callback_query(F.data == "cb_main_menu_back_doctor")
async def main_menu_back(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.clear()

    await callback.message.answer(text="--Главное меню--\n"
                                       "Выберите опцию из функций ниже:\n", reply_markup=doctor_kb.main_menu_doctor)

@doctor_router.callback_query(F.data == "cb_sel_analysis_patient")
async def analysis_select_patient(callback: CallbackQuery):
    await callback.answer()

    patients = await sql.User_doctor.select_patient()

    await callback.message.edit_text("Список пациентов:\n" + "\n".join(patients), reply_markup=doctor_kb.back_menu_analysis_doctor)

@doctor_router.callback_query(F.data == "cb_analysis")
async def analysis_menu(callback: CallbackQuery):
    await callback.answer()

    await callback.message.edit_text(f"--Меню обработки анализов--\n"
                                     f"Выберите опцию ниже:\n", reply_markup=doctor_kb.analysis_menu_doctor)

@doctor_router.callback_query(F.data == "cb_sel_analysis")
async def analysis_history_select(callback: CallbackQuery):
    await callback.answer()

    history = await sql.User_doctor.select_analysis_history()

    await callback.message.edit_text("История анализов:\n" + "\n".join(history), reply_markup=doctor_kb.back_menu_analysis_doctor)

@doctor_router.callback_query(F.data == "cb_sel_health_indicators")
async def health_indicators_select_doctor(callback: CallbackQuery):
    await callback.answer()
    indicators = await sql.User_doctor.select_health_indicators()

    await callback.message.edit_text("История показателей здоровья:\n" + "\n".join(indicators), reply_markup=doctor_kb.back_menu_doctor)

@doctor_router.callback_query(F.data == "cb_sel_treatment_history")
async def treatment_history_select_doctor(callback: CallbackQuery):
    await callback.answer()

    t_his = await sql.User_doctor.select_treatment_history()

    await callback.message.edit_text("Истории лечений пациентов:\n" + "\n".join(t_his), reply_markup=doctor_kb.end_SPL)

@doctor_router.callback_query(F.data == "cb_confirm_SPL")
async def health_indicators_select_doctor(callback: CallbackQuery):
    await callback.answer()

    data = await doctor_apply_med.get()

    await sql.User_doctor.insert_SPL(data["id_disease"], data["id_medicament"], data["patient_id"])


    await callback.message.edit_text("Данные подтвержденны, результат отправлен в базу данных\n", reply_markup=doctor_kb.back_menu_doctor)


@doctor_router.callback_query(F.data == "cb_SPL_end")
async def health_indicators_select_doctor(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.set_state(s.SPL_end.id_treatment)

    await callback.message.answer("Введите ID лечения:\n")

@doctor_router.message(s.SPL_end.id_treatment)
async def id_treatment_SPL_end(message: Message, state: FSMContext):
    await state.update_data(id_treatment=message.text)
    await state.set_state(s.SPL_end.eff_med)
    await message.answer("Записано\nВведите эффективность лечения:")

@doctor_router.message(s.SPL_end.eff_med)
async def id_treatment_SPL_end(message: Message, state: FSMContext):
    await state.update_data(eff_med=message.text)
    await state.set_state(s.SPL_end.data_check)
    data = await state.get_data()
    await message.answer("Записано\n"
                         f"ID лечения - {data["id_treatment"]}\n"
                         f"Эффективность лечения - {data["eff_med"]}\n"
                         f"Всё верно? (Да/Нет)")


@doctor_router.message(s.SPL_end.data_check)
async def insert_patient_end(message: Message, state: FSMContext):
    await state.update_data(data_check=message.text)
    data = await state.get_data()
    if data["data_check"] == "Да":
        doctor = sql.User_doctor

        await doctor.update_treatment(data["id_treatment"], data["eff_med"])
        await state.clear()
        await message.answer("Данные записаны", reply_markup=doctor_kb.back_menu_doctor)
    elif data["data_check"] == "Нет":
        await state.clear()
        await state.set_state(s.SPL_end.id_treatment)
        await message.answer("Введите ID лечения:\n")
    else:
        await message.answer("Неизветсный ответ. Попробуйте ещё раз")

@doctor_router.callback_query(F.data == "cb_apply_SPL")
async def health_indicators_select_doctor(callback: CallbackQuery):
    await callback.answer()
    indicators = await sql.User_doctor.select_health_indicators()

    await callback.message.edit_text("История показателей здоровья:\n" + "\n".join(indicators), reply_markup=doctor_kb.back_menu_doctor)


@doctor_router.callback_query(F.data == "cb_func_panel")
async def health_indicators_select_doctor(callback: CallbackQuery):
    await callback.answer()

    await callback.message.edit_text("--Меню функций--\n"
                                     "Выберите функцию из списка ниже", reply_markup=doctor_kb.func_panel)

@doctor_router.callback_query(F.data == "cb_func_calculate")
async def func_calculate_doctor(callback: CallbackQuery):
    await callback.answer()

    await callback.message.edit_text("--Функции подсчёта--\n"
                                     "Выберите функцию из списка ниже", reply_markup=doctor_kb.func_panel_1)

@doctor_router.callback_query(F.data == "cb_func_explore")
async def func_explore_doctor(callback: CallbackQuery):
    await callback.answer()

    await callback.message.edit_text("--Исследовательские функции--\n"
                                     "Выберите функцию из списка ниже", reply_markup=doctor_kb.func_panel_2)

@doctor_router.callback_query(F.data == "cb_func_check")
async def func_check_doctor(callback: CallbackQuery):
    await callback.answer()

    await callback.message.edit_text("--Функции проверки--\n"
                                     "Выберите функцию из списка ниже", reply_markup=doctor_kb.func_panel_3)


@doctor_router.callback_query(F.data == "cb_func_calculate_1")
async def func_calculate_1_doctor(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.set_state(s.IMT.hieght)

    await callback.message.answer("Введите значение роста (см):")


@doctor_router.message(s.IMT.hieght)
async def func_calculate_1_doctor_hieght(message: Message, state: FSMContext):
    await state.update_data(hieght=int(message.text))
    await state.set_state(s.IMT.weight)
    await message.answer("Введите значение веса (кг):")

@doctor_router.message(s.IMT.weight)
async def func_calculate_1_doctor_weight(message: Message, state: FSMContext):
    await state.update_data(weight=int(message.text))
    data = await state.get_data()

    imt_res = await sql.User_doctor.cal_imt(data["hieght"], data["weight"])
    await state.clear()

    await message.answer(f"Рост - {data["hieght"]} см\n"
                         f"Вес - {data["weight"]} кг\n"
                         f"ИМТ - {int(imt_res[0][0])}", reply_markup=doctor_kb.return_func)

@doctor_router.callback_query(F.data == "cb_func_calculate_2")
async def func_calculate_2_doctor(callback: CallbackQuery):
    await callback.answer()

    res_avg_dis = await sql.User_doctor.cal_res_avg_dis()
    data = res_avg_dis[0][0]
    data = data.replace("{", "")
    data = data.replace("}", "")
    data = list(map(lambda x: x.split(sep=": ")[1], data.split(sep=", ")))

    await callback.message.edit_text("Информация о болезни пациентов:\n"
                                     f"Всего пациентов с лечением - {data[1]}\n"
                                     f"Средняя серьёзность болезни - {data[2]}\n"
                                     f"Максимальная серьёзность болезни - {data[3]}\n"
                                     f"Уровень серьёзности - {data[0]}\n", reply_markup=doctor_kb.return_func)

@doctor_router.callback_query(F.data == "cb_func_explore_1")
async def cb_func_explore_1_doctor(callback: CallbackQuery):
    await callback.answer()

    range_treatment = await sql.User_doctor.range_treatment()

    await callback.message.edit_text("Рейтинг пациентов по кол-ву лечений:\n"
                                     + "\n".join(range_treatment), reply_markup=doctor_kb.return_func)

@doctor_router.callback_query(F.data == "cb_func_explore_2")
async def cb_func_explore_2_doctor(callback: CallbackQuery):
    await callback.answer()

    indicators = await sql.User_doctor.avg_indicators()

    await callback.message.edit_text("Статистика параметров здоровья:\n"
                                     +"\n".join(indicators) + "\n", reply_markup=doctor_kb.return_func)

@doctor_router.callback_query(F.data == "cb_func_check_1")
async def cb_func_check_1_doctor(callback: CallbackQuery):
    await callback.answer()

    res_avg = await sql.User_doctor.avg_eff_med()

    await callback.message.edit_text(f"Средняя эффективность лечения: {round(res_avg[1], 2)}\n"
                                     f"(всего кол-во лечений: {res_avg[0]})", reply_markup=doctor_kb.return_func)

@doctor_router.callback_query(F.data == "cb_func_check_2")
async def cb_func_check_2_doctor(callback: CallbackQuery):
    await callback.answer()

    res_contr = await sql.User_doctor.most_popular_contr()

    await callback.message.edit_text(f"Самый распрастранённые противопоказания среди мужчин:\n\n"
                                     +"\n".join(res_contr), reply_markup=doctor_kb.return_func)











