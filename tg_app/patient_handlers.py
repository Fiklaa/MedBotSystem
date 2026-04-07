from functools import wraps
from typing import Callable

from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
#from typing import Union

import sql_app as sql
import SPL
import asyncio
from shared.file_queue import FileQueue

import patinet_state as s
import patient_kb


patient_queue_trigger = FileQueue(queue_name="doctor_trigger")

patient_router = Router()

@patient_router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    #await message.answer(message.from_user.id)
    tmp = await sql.User_patient.check_registr(message.from_user.id)
    print(f"{tmp=}")
    existing_user = tmp[0] if tmp else None

    if existing_user:
        await message.answer(
            f"Добро пожаловать обратно, {existing_user.first_name}!\n"
            f"Вы уже зарегистрированы.\n"
            f"Ваш chat_id = {existing_user.chat_id} ({message.from_user.id == existing_user.chat_id})",
            reply_markup=patient_kb.main_menu_patient
        )
    else:
        await message.answer(
            "Добро пожаловать! Давайте зарегистрируем вас в системе.\n"
            "Для начала, введите ваше имя"
        )
        await state.set_state(s.Registration.first_name)

@patient_router.message(Command("main_menu"))
async def main_menu(message: Message, state: FSMContext):
    await state.clear()
    print(f"DEBUG: User ID: {message.from_user.id}, Chat ID: {message.chat.id}")
    print(f"DEBUG: Текущее состояние state: {await state.get_state()}")
    await message.answer(text="--Главное меню--\n"
                              "Вы уже зарегистрированны\n"
                              "Выберите опцию из функций ниже:\n", reply_markup=patient_kb.main_menu_patient)

@patient_router.callback_query(F.data == "cb_back_main_menu_patient")
async def main_menu_back(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.clear()

    await callback.message.answer(text="--Главное меню--\n"
                                       "Вы уже зарегистрированны\n"
                                       "Выберите опцию из функций ниже:\n", reply_markup=patient_kb.main_menu_patient)



# ----------------- Действия с аллергией ---------------------------
@patient_router.callback_query(F.data == "cb_allergies_patient")
async def allergies_menu(callback: CallbackQuery):
    await callback.answer()

    await callback.message.edit_text("Меню действия \"Аллергии\"\n", reply_markup=patient_kb.allergies_menu_patient)


@patient_router.callback_query(F.data == "cb_analysis_patient")
async def select_allergies_patient(callback: CallbackQuery):
    await callback.answer()

    analysis = await sql.User_patient.select_analysis(callback.from_user.id)

    await callback.message.edit_text("История анализов:\n" + "\n".join(analysis), reply_markup=patient_kb.back_menu_patient)

@patient_router.callback_query(F.data == "cb_sel_allergies_patient")
async def select_allergies_patient(callback: CallbackQuery):
    await callback.answer()

    allergies = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=False)

    await callback.message.edit_text("Список аллергий:\n" + "\n".join(allergies), reply_markup=patient_kb.back_allergies_patient)

@patient_router.callback_query(F.data == "cb_ins_allergies_patient")
async def insert_allergies_patient(callback: CallbackQuery):
    await callback.answer()

    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text("Выберите из списка аллергии, которые хотите добавить:\n"
                                     "(не больше 7 шт)\n", reply_markup= await patient_kb.insert_allergies_patient(allergies_list))

@patient_router.callback_query(F.data == "cb_del_allergies_patient")
async def delete_allergies_patient(callback: CallbackQuery):
    await callback.answer()

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text("Выберите из списка аллергии, которые хотите удалить:\n",
                                     reply_markup=await patient_kb.delete_allergies_patient(allergies_list))
# ------------------- Конец дейтсвий с аллергиями --------------------


# ------------------ Действия с противопоказаниями ----------------
@patient_router.callback_query(F.data == "cb_contr_patient")
async def contr_menu(callback: CallbackQuery):
    await callback.answer()

    await callback.message.edit_text("Меню действия \"Противопоказания\"\n", reply_markup=patient_kb.contr_menu_patient)

@patient_router.callback_query(F.data == "cb_sel_contr_patient")
async def select_contr_patient(callback: CallbackQuery):
    await callback.answer()

    contres = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=False)

    await callback.message.edit_text("Список противопоказаний:\n" + "\n".join(contres), reply_markup=patient_kb.back_contr_patient)

@patient_router.callback_query(F.data == "cb_ins_contr_patient")
async def insert_contr_patient(callback: CallbackQuery):
    await callback.answer()

    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text("Выберите из списка противопоказания, которые хотите добавить:\n"
                                     "(не больше 7 шт)\n", reply_markup= await patient_kb.insert_contr_patient(contr_list))

@patient_router.callback_query(F.data == "cb_del_contr_patient")
async def delete_contr_patient(callback: CallbackQuery):
    await callback.answer()

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text("Выберите из списка противопоказания, которые хотите удалить:\n",
                                     reply_markup=await patient_kb.delete_contr_patient(contr_list))
# ----------------- Конец действий с противопоказанийями -------------





# ---------------- Регистрация индикаторов здоровья --------------------
@patient_router.callback_query(F.data == "cb_health_indicators_patient")
async def insert_patient_health_indicator(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.set_state(s.Health_Indicators.blood_presure_systolic)
    await callback.message.answer("Введите верхнее артериальное давление:"
                                  "(для пропуска введите точку \".\"\n")

@patient_router.message(s.Health_Indicators.blood_presure_systolic)
async def insert_patient_health_indicator_blood_presure_systolic(message: Message, state: FSMContext):
    await state.update_data(blood_presure_systolic=message.text if message.text != '.' else None)
    await state.set_state(s.Health_Indicators.blood_presure_diastolic)
    await message.answer("Записано\n"
                         "Введите нижнее артериальное давление:\n"
                         "(для пропуска введите точку \".\"\n")

@patient_router.message(s.Health_Indicators.blood_presure_diastolic)
async def insert_patient_health_indicator_blood_presure_diastolic(message: Message, state: FSMContext):
    await state.update_data(blood_presure_diastolic=message.text if message.text != '.' else None)
    await state.set_state(s.Health_Indicators.heart_rate)
    await message.answer("Записано\n"
                         "Введите свой пульс:\n"
                         "(для пропуска введите точку \".\"\n")

@patient_router.message(s.Health_Indicators.heart_rate)
async def insert_patient_health_indicator_heart_rate(message: Message, state: FSMContext):
    await state.update_data(heart_rate=message.text if message.text != '.' else None)
    await state.set_state(s.Health_Indicators.bode_temperature)
    await message.answer("Записано\n"
                         "Введите температуру тела:\n"
                         "(для пропуска введите точку \".\"\n")

@patient_router.message(s.Health_Indicators.bode_temperature)
async def insert_patient_health_indicator_bode_temperature(message: Message, state: FSMContext):
    await state.update_data(bode_temperature=message.text if message.text != '.' else None)
    await state.set_state(s.Health_Indicators.oxygen_seturation)
    await message.answer("Записано\n"
                         "Введите концентрацию кислорода в крови:\n"
                         "(для пропуска введите точку \".\"\n")

@patient_router.message(s.Health_Indicators.oxygen_seturation)
async def insert_patient_health_indicator_oxygen_seturation(message: Message, state: FSMContext):
    await state.update_data(oxygen_seturation=message.text if message.text != '.' else None)
    await state.set_state(s.Health_Indicators.remark_description)
    await message.answer("Записано\n"
                         "Введите доп. информацию:\n"
                         "(для пропуска введите точку \".\"\n")

@patient_router.message(s.Health_Indicators.remark_description)
async def insert_patient_health_indicator_remark_description(message: Message, state: FSMContext):
    await state.update_data(remark_description=message.text if message.text != '.' else None)
    await state.set_state(s.Health_Indicators.data_check)

    data = await state.get_data()
    await message.answer(f"Проверьте внесённые данные:\n"
                         f"АД верхнее - {data["blood_presure_systolic"]}\n"
                         f"АД нижнее  - {data["blood_presure_diastolic"]}\n"
                         f"Пульс - {data["heart_rate"]}\n"
                         f"Температура тела - {data["bode_temperature"]}\n"
                         f"Концентрация кислорода в крови - {data["oxygen_seturation"]}\n"
                         f"Дополнительная информация - {data["remark_description"]}\n"
                         f"Данные внесены верно? [Да/Нет]")

@patient_router.message(s.Health_Indicators.data_check)
async def insert_patient_end(message: Message, state: FSMContext):
    await state.update_data(data_check=message.text)
    data = await state.get_data()
    if data["data_check"] == "Да":
        patinet = sql.User_patient
        new_data = [message.from_user.id]
        new_data.extend(list(data.values()))
        print(f"{new_data=}")

        await patinet.insert_health_indicators(new_data[0], new_data[1], new_data[2], new_data[3], new_data[4], new_data[5], new_data[6])
        await state.clear()
        await message.answer("Данные записаны", reply_markup=patient_kb.back_menu_patient)
    elif data["data_check"] == "Нет":
        await state.clear()
        await state.set_state(s.Health_Indicators.blood_presure_systolic)
        await message.answer("Введите верхнее артериальное давление:"
                                      "(для пропуска введите точку \".\"\n")
    else:
        await message.answer("Неизветсный ответ. Попробуйте ещё раз")
# ------------ Конец регистарции индикаторов здоровья -----------------------


# ----------------- Регистрация нового аккаунта (чата тг) ------------------
@patient_router.message(s.Registration.first_name)
async def insert_patient_first_name(message: Message, state: FSMContext):
    await state.update_data(first_name=message.text)
    await state.set_state(s.Registration.last_name)
    await message.answer("Записано\n"
                         "Далее введите фамилию\n")

@patient_router.message(s.Registration.last_name)
async def insert_patient_last_name(message: Message, state: FSMContext):
    await state.update_data(last_name=message.text)
    await state.set_state(s.Registration.gender)
    await message.answer("Записано\n"
                         "Далее введите Ваш пол (М/Ж)\n")

@patient_router.message(s.Registration.gender)
async def insert_patient_gender(message: Message, state: FSMContext):
    await state.update_data(gender=message.text)
    await state.set_state(s.Registration.birth_date)
    await message.answer("Записано\n"
                         "Далее введите Вашу дату рождения\n"
                         "(формат: YYYY-MM-DD)\n")

@patient_router.message(s.Registration.birth_date)
async def insert_patient_birth_date(message: Message, state: FSMContext):
    await state.update_data(birth_date=message.text)
    await state.set_state(s.Registration.phone_num)
    await message.answer("Записано\n"
                         "Далее введите Ваш номер телеофна\n"
                         "(формат: 89121234567)\n"
                         "Можно не настоящий))")

@patient_router.message(s.Registration.phone_num)
async def insert_patient_phone_num(message: Message, state: FSMContext):
    await state.update_data(phone_num=message.text)
    await message.answer("Данные записаны")
    await state.set_state(s.Registration.data_check)
    data = await state.get_data()
    await message.answer(f"Проверьте внесённые данные:\n"
                         f"Имя - {data["first_name"]}\n"
                         f"Фамилия - {data["last_name"]}\n"
                         f"Пол (М/Ж) - {data["gender"]}\n"
                         f"Дата рождения (YYYY-MM-DD) - {data["birth_date"]}\n"
                         f"Номер телефона (89121234567) - {data["phone_num"]}\n"
                         f"Данные внесены верно? [Да/Нет]")

@patient_router.message(s.Registration.data_check)
async def insert_patient_end(message: Message, state: FSMContext):
    await state.update_data(data_check=message.text)
    data = await state.get_data()
    if data["data_check"] == "Да":
        patinet = sql.User_patient
        new_data = [message.from_user.id]
        new_data.extend(list(data.values()))
        print(f"{new_data=}")

        await patinet.insert_patient(new_data[0], new_data[1], new_data[2], new_data[3], new_data[4], new_data[5])
        await state.clear()
        await message.answer("Данные записаны", reply_markup=patient_kb.back_menu_patient)
    elif data["data_check"] == "Нет":
        await state.clear()
        await state.set_state(s.Registration.first_name)
        await message.answer("Повтор записи в таблицу:\n"
                             "Введите своё Имя")
    else:
        await message.answer("Неизветсный ответ. Попробуйте ещё раз")

# ------------------------ Конец регистрации (чата тг) -------------------

# ---------- Система подбора лекарств -------------------------------------
@patient_router.callback_query(F.data == "cb_SPL_patient")
async def SPL_menu(callback: CallbackQuery):
    await callback.answer()

    await callback.message.edit_text("Меню действий\n\"Система подбора лекарств\"\n", reply_markup=patient_kb.SPL_menu_patient)

@patient_router.callback_query(F.data == "cb_sel_SPL_patient")
async def SPL_select_menu(callback: CallbackQuery):
    await callback.answer()

    treatnment_results = await sql.User_patient.select_treatnment_all(callback.from_user.id)

    await callback.message.edit_text("История процедур лечений:\n" + "\n".join(treatnment_results), reply_markup=patient_kb.back_menu_patient)

@patient_router.callback_query(F.data == "cb_ins_SPL_patient")
async def SPL_ins_menu(callback: CallbackQuery):
    await callback.answer()

    await callback.message.edit_text("Вам предстоит ответить на 10 вопросов о состоянии Вашего здоровья\n"
                                     "Ответом послужит число по шкале от 1 до 10\n"
                                     "Исправить ответ будет невозможно, будьте внимательны!"
                                     , reply_markup=patient_kb.SPL_check)

@patient_router.callback_query(F.data == "cb_SPL_start")
async def SPL_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.clear()
    await state.set_state(s.SPL.question1)
    await callback.message.answer("Процедура начата\n"
                                  "1 вопрос:\n"
                                  "Опишите уровень понимания инструкции от Ikea без картинок?\n"
                                  "(10 = легко, 0 = для меня это древние руны)")

@patient_router.message(s.SPL.question1)
async def insert_patient_health_question1(message: Message, state: FSMContext):
    await state.update_data(question1=int(message.text))
    await state.set_state(s.SPL.question2)
    await message.answer("Записано\n"
                         "2 вопрос:\n"
                         "Опишите степень головокружения от количества открытых вкладок в браузере?\n"
                         "(10 = всё под контролем, 0 = помогите, я заблудился/ась в своём же мозгу)")

@patient_router.message(s.SPL.question2)
async def insert_patient_health_question2(message: Message, state: FSMContext):
    await state.update_data(question2=int(message.text))
    await state.set_state(s.SPL.question3)
    await message.answer("Записано\n"
                         "3 вопрос:\n"
                         "Опишите частоту философских размышлений о лайках/реакциях в соцсетях, пока моешь посуду?\n"
                         "(10 - моя раковина — кафедра экзистенциальной мысли, 0 = никогда)")

@patient_router.message(s.SPL.question3)
async def insert_patient_health_question3(message: Message, state: FSMContext):
    await state.update_data(question3=int(message.text))
    await state.set_state(s.SPL.question4)
    await message.answer("Записано\n"
                         "4 вопрос:\n"
                         "Опишите уровень «социальной батарейки» к концу рабочего дня?\n"
                         "(10 = хоть на вечеринку, 0 = мне нужен режим «в самолёте»)")

@patient_router.message(s.SPL.question4)
async def insert_patient_health_question4(message: Message, state: FSMContext):
    await state.update_data(question4=int(message.text))
    await state.set_state(s.SPL.question5)
    await message.answer("Записано\n"
                         "5 вопрос:\n"
                         "Опишите уровень зависимости от кофеина как от системы жизнеобеспечения?\n"
                         "(10 = моя кровь — это капучино на мендальном, 0 = пью воду)")

@patient_router.message(s.SPL.question5)
async def insert_patient_health_question5(message: Message, state: FSMContext):
    await state.update_data(question5=int(message.text))
    await state.set_state(s.SPL.question6)
    await message.answer("Записано\n"
                         "6 вопрос:\n"
                         "Оцените степень убеждённости, что ваш кот/собака/фикус, вас осуждает?\n"
                         "(10 = он/она/оно ведёт тайный дневник, 0 = нет)")

@patient_router.message(s.SPL.question6)
async def insert_patient_health_question6(message: Message, state: FSMContext):
    await state.update_data(question6=int(message.text))
    await state.set_state(s.SPL.question7)
    await message.answer("Записано\n"
                         "7 вопрос:\n"
                         "Оцените силу магнитного притяжения между вами и холодильником после 22:00?\n"
                         "(0 = нет, 10 = это сильнее гравитации)")

@patient_router.message(s.SPL.question7)
async def insert_patient_health_question7(message: Message, state: FSMContext):
    await state.update_data(question7=int(message.text))
    await state.set_state(s.SPL.question8)
    await message.answer("Записано\n"
                         "8 вопрос:\n"
                         "Оцените частоту «синдрома потерянного конца истории», когда забываешь, о чём рассказывал?\n"
                         "(10 = мой рассказ — это квест с потерянным финалом, 0 = никогда)")

@patient_router.message(s.SPL.question8)
async def insert_patient_health_question8(message: Message, state: FSMContext):
    await state.update_data(question8=int(message.text))
    await state.set_state(s.SPL.question9)
    await message.answer("Записано\n"
                         "9 вопрос:\n"
                         "Оцените глубину «прокрастинационной ямы», в которой вы находитесь прямо сейчас? \n"
                         "(10 = копаю на глубину Марианской впадины, 0 = всё сделано в срок (нет :) ))")

@patient_router.message(s.SPL.question9)
async def insert_patient_health_question9(message: Message, state: FSMContext):
    await state.update_data(question9=int(message.text))
    await state.set_state(s.SPL.question10)
    await message.answer("Записано\n"
                         "10 вопрос:\n"
                         "Оцените общий уровень абсурдности вашего текущего жизненного эпизода? \n"
                         "(10 - сюрреалистичный блокбастер с элементами чёрной комедии, 0 = скучная документалка)")

@patient_router.message(s.SPL.question10)
async def insert_patient_health_question10(message: Message, state: FSMContext):
    await state.update_data(question10=int(message.text))
    data = await state.get_data()
    data = list(data.values())

    SPL_model = SPL.SPL_KNN(data)

    predicted_disease = SPL_model.calculate_med()

    result_disease = predicted_disease[0][0]

    medicaments = await sql.User_SPL.select_medicament(result_disease)

    contrad = await sql.User_SPL.select_contr(message.from_user.id)
    alergs = await sql.User_SPL.select_alerg(message.from_user.id)

    pre_result_med = await sql.User_SPL.result_medication_selection(
        list(map(lambda x: x[0], medicaments)),
        contrad,
        alergs
    )

    result_medication = SPL_model.choose_medication(list(pre_result_med))

    await message.answer("Записано\n"
                         "Данные переданы в систему подбора лекарств.\n"
                         "Скоро доктор проверит результаты и Вы получите уведомление\n"
                         f"{'\n'.join(list(map(lambda x: f"{x[0], x[1]}", predicted_disease)))}\n\n"
                         f"{'\n'.join(list(map(lambda x: f"{x[0], x[1]}", medicaments)))}\n\n"
                         f"{'\n'.join(list(map(lambda x: str(x), contrad)))}\n\n"
                         f"{'\n'.join(list(map(lambda x: str(x), alergs)))}\n\n"
                         f"{'\n'.join(list(map(lambda x: f"{x[0], x[1]}", pre_result_med)))}\n\n"
                         f"Итоговый выбор лекарства:\n{result_medication}", reply_markup=patient_kb.back_menu_patient)

    data = {"chat_id":message.from_user.id,
            "predicted_disease":list(map(lambda x: int(x[0]), predicted_disease)),
            "disease_procent":list(map(lambda x: float(x[1]), predicted_disease)),
            "result_disease":result_disease,
            "medicaments":list(map(lambda x: int(x[0]), medicaments)),
            "contrad":contrad,
            "alergs":alergs,
            "pre_result_med":list(map(lambda x: int(x[0]), pre_result_med)),
            "result_medication":list(map(lambda x: int(x[0]), result_medication))}

    filename = await patient_queue_trigger.put(data)
    print(f" Показатели здоровья записаны в файл: {filename}")

    await sql.User_patient.insert_treatment(message.from_user.id)










