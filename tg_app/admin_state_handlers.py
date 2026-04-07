from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
import admin_state as s

import admin_kb
import sql_app as sql


admin_state_router = Router()


@admin_state_router.callback_query(F.data == "cb_tables_disease_sel")
async def select_disease(callback: CallbackQuery):
    await callback.answer()

    result = await sql.User_admin.do_disease()

    text = f"Вывод (SELECT) таблицы Disease_list:\n"
    cols = [column.key for column in result[0].__table__.columns]
    cols_text = "Столбцы таблицы:\n" + "----".join(cols) + "\n\n"
    tmp_text = []

    for value in result:
        tmp = f"{value.id_disease}----{value.name_disease}----{value.disease_seriousness}----{value.description_disease}\n"
        tmp_text.append(tmp)

    await callback.message.answer(text+cols_text+"\n".join(tmp_text), reply_markup=admin_kb.back_menu_disease)

@admin_state_router.callback_query(F.data == "cb_tables_disease_upd")
async def update_disease(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.clear()
    await state.set_state(s.Disease_upd.id_disease)
    await callback.message.answer("Выбрано действие UPDATE в Disease_list:\n"
                                  "Введите \"Номер болезни\" (id_disease)\n")

@admin_state_router.message(s.Disease_upd.id_disease)
async def update_disease_id_disease(message: Message, state: FSMContext):
    print(f"DEBUG: insert_disease_seriousness вызван!")
    print(f"DEBUG: Получен текст: {message.text}")
    print(f"DEBUG: Текущее состояние: {await state.get_state()}")
    prev_id = int(message.text)
    old_record = await sql.User_admin.do_disease(flag="sel1", sel_id=prev_id)
    if old_record:
        s.Disease_upd.prev_record = old_record[0]
        tmp_text = f"{old_record[0].id_disease}----{old_record[0].name_disease}----{old_record[0].disease_seriousness}----{old_record[0].description_disease}"
        await message.answer(f"Запись в таблице под номером {prev_id}:\n"+tmp_text+"\n", reply_markup=admin_kb.update_index_disease)
        await state.update_data(id_disease=message.text)
        await state.set_state(s.Disease_upd.name_disease)
        await message.answer("Выбрано действие UPDATE в Disease_list:\n"
                             "Введите новое \"Название болезни\" (name_disease)\n"
                             "(для пропуска ввода изменений введите '.')\n")
    else:
        await message.answer(f"Под таким номер записи в таблице нет", reply_markup=admin_kb.update_index_disease)


@admin_state_router.message(s.Disease_upd.name_disease)
async def update_disease_name_disease(message: Message, state: FSMContext):
    await state.update_data(name_disease=message.text if message.text != '.' else None)
    await state.set_state(s.Disease_upd.disease_seriousness)
    await message.answer("Выбрано действие UPDATE в Disease_list:\n"
                         "Введите новою \"Степень серьёзности болезни\" (disease_seriousness)\n"
                         "(для пропуска ввода изменений введите '.')\n")

@admin_state_router.message(s.Disease_upd.disease_seriousness)
async def update_disease_disease_seriousness(message: Message, state: FSMContext):
    await state.update_data(disease_seriousness=message.text if message.text != '.' else None)
    await state.set_state(s.Disease_upd.description_disease)
    await message.answer("Выбрано действие UPDATE в Disease_list:\n"
                         "Введите новое \"Описание болезни\" (description_disease)\n"
                         "(для пропуска ввода изменений введите '.')\n")

@admin_state_router.message(s.Disease_upd.description_disease)
async def update_disease_disease_seriousness(message: Message, state: FSMContext):
    await state.update_data(description_disease=message.text if message.text != '.' else None)
    await state.set_state(s.Disease_upd.data_check)
    await message.answer("Данные записаны")
    data = await state.get_data()
    await message.answer(f"Обновление записи в таблицу Disease_list:\n"
                         f"id_disease - {data["id_disease"] if data["id_disease"] else s.Disease_upd.prev_record.id_disease}\n"
                         f"name_disease - {data["name_disease"] if data["name_disease"] else s.Disease_upd.prev_record.name_disease}\n"
                         f"disease_seriousness - {data["disease_seriousness"] if data["disease_seriousness"] else s.Disease_upd.prev_record.disease_seriousness}\n"
                         f"description_disease - {data["description_disease"] if data["description_disease"] else s.Disease_upd.prev_record.description_disease}\n"
                         f"Данные внесены верно? [Да/Нет/Отмена]")

@admin_state_router.message(s.Disease_upd.data_check)
async def insert_disease_end(message: Message, state: FSMContext):
    await state.update_data(data_check=message.text)
    data = await state.get_data()
    if data["data_check"] == "Да":
        temp = sql.User_admin
        updated_data = list(data.values())[0:-1]
        print(updated_data)
        for index, value in enumerate(updated_data):
            if not value:
                match index:
                    case 1:
                        updated_data[1] = s.Disease_upd.prev_record.name_disease
                    case 2:
                        updated_data[2] = s.Disease_upd.prev_record.disease_seriousness
                    case 3:
                        updated_data[3] = s.Disease_upd.prev_record.description_disease
        print(updated_data)
        await temp.do_disease(*updated_data,
                              flag="upd")
        await state.clear()
        await message.answer("Данные записаны", reply_markup=admin_kb.back_menu_disease)
    elif data["data_check"] == "Нет":
        await state.clear()
        await message.answer("Повтор записи в таблицу:", reply_markup=admin_kb.rewrite_disease_data)
    elif data["data_check"] == "Отмена":
        await state.clear()
        await message.answer("Отмена записи в таблицу", reply_markup=admin_kb.back_menu_disease)
    else:
        await message.answer("Неизветсный ответ", reply_markup=admin_kb.recheck_disease_data)


@admin_state_router.callback_query(F.data == "cb_tables_disease_del")
async def delete_disease(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    await state.clear()
    await state.set_state(s.Disease_del.id_disease)
    await callback.message.answer("Выбрано действие DELETE в Disease_list:\n"
                                  "Введите \"Номер болезни\" (id_disease)\n")

@admin_state_router.message(s.Disease_del.id_disease)
async def delete_disease_check(message: Message, state: FSMContext):
    sus_id = int(message.text)
    old_record = await sql.User_admin.do_disease(flag="sel1", sel_id=sus_id)
    if old_record:
        await state.update_data(id_disease=sus_id)
        tmp_text = f"{old_record[0].id_disease}----{old_record[0].name_disease}----{old_record[0].disease_seriousness}----{old_record[0].description_disease}"
        await message.answer(f"Запись в таблице под номером {sus_id}:\n" + tmp_text + "\n",
                             reply_markup=admin_kb.delete_index_disease)
        await message.answer("Выбрано действие DELETE в Disease_list:\n"
                             "Вы точно хотите удалить выбранную запись?\n", reply_markup=admin_kb.delete_choice_disease)

    else:
        await message.answer(f"Под таким номер записи в таблице нет", reply_markup=admin_kb.delete_index_disease)

@admin_state_router.callback_query(F.data == "cb_tables_disease_del_true")
async def delete_disease_true(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    data = await state.get_data()

    tmp = sql.User_admin
    res = await tmp.do_disease(flag="del", sel_id=data["id_disease"])
    await callback.message.answer("Удаление завершено", reply_markup=admin_kb.back_menu_disease)

@admin_state_router.callback_query(F.data.in_(["cb_tables_disease_ins", "cb_tables_disease_rewrite"]))
async def insert_disease_name(callback: CallbackQuery, state: FSMContext):
    print("Работает")
    print(f"DEBUG: User ID: {callback.from_user.id}, Chat ID: {callback.message.chat.id}")
    print(f"DEBUG: insert_disease_name вызван")
    print(f"DEBUG: Текущее состояние ДО set_state: {await state.get_state()}")
    await callback.answer()
    await state.set_state(s.Disease_ins.name_disease)
    await callback.message.answer("Выбрано действие INSERT в Disease_list:\n"
                                  "Введите \"Название болези\" (name_disease)\n")
    print(f"DEBUG: Текущее состояние ПОСЛЕ set_state: {await state.get_state()}")

@admin_state_router.message(s.Disease_ins.name_disease)
async def insert_disease_seriousness(message: Message, state: FSMContext):
    print(f"DEBUG: insert_disease_seriousness вызван!")
    print(f"DEBUG: Получен текст: {message.text}")
    print(f"DEBUG: Текущее состояние: {await state.get_state()}")
    await state.update_data(name_disease=message.text)
    await state.set_state(s.Disease_ins.disease_seriousness)
    await message.answer("Выбрано действие INSERT в Disease_list:\n"
                         "Введите \"Степень серьёзности болезни\" (disease_seriousness)\n")

@admin_state_router.message(s.Disease_ins.disease_seriousness)
async def insert_disease_description(message: Message, state: FSMContext):
    await state.update_data(disease_seriousness=message.text)
    await state.set_state(s.Disease_ins.description_disease)
    await message.answer("Выбрано действие INSERT в Disease_list:\n"
                         "Введите \"Описание болезни\" (description_disease)\n"
                         "[Если нет описания - введите точку \'.\']")

@admin_state_router.message(s.Disease_ins.description_disease)
async def insert_disease_data_check(message: Message, state: FSMContext):
    await state.update_data(description_disease=message.text if message.text != '.' else None)
    await state.set_state(s.Disease_ins.data_check)
    await message.answer("Данные записаны")
    data = await state.get_data()
    await message.answer(f"Запись в таблицу Disease_list:\n"
                         f"name_disease - {data["name_disease"]}\n"
                         f"disease_seriousness - {data["disease_seriousness"]}\n"
                         f"description_disease - {data["description_disease"]}\n"
                         f"Данные внесены верно? [Да/Нет/Отмена]")

@admin_state_router.callback_query(F.data == "cb_tables_disease_recheck")
async def insert_disease_recheck(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    data = await state.get_data()
    await callback.message.answer(f"Запись в таблицу Disease_list:\n"
                         f"name_disease - {data["name_disease"]}\n"
                         f"disease_seriousness - {data["disease_seriousness"]}\n"
                         f"description_disease - {data["description_disease"]}\n"
                         f"Данные внесены верно? [Да/Нет/Отмена]")
    await state.set_state(s.Disease_ins.data_check)

@admin_state_router.message(s.Disease_ins.data_check)
async def insert_disease_end(message: Message, state: FSMContext):
    await state.update_data(data_check=message.text)
    data = await state.get_data()
    if data["data_check"] == "Да":
        temp = sql.User_admin
        await temp.do_disease(*data.values(),
                              flag="ins")
        await state.clear()
        await message.answer("Данные записаны", reply_markup=admin_kb.back_menu_disease)
    elif data["data_check"] == "Нет":
        await state.clear()
        await message.answer("Повтор записи в таблицу:", reply_markup=admin_kb.rewrite_disease_data)
    elif data["data_check"] == "Отмена":
        await state.clear()
        await message.answer("Отмена записи в таблицу", reply_markup=admin_kb.back_menu_disease)
    else:
        await message.answer("Неизветсный ответ", reply_markup=admin_kb.recheck_disease_data)





#
# @admin_state_router.message()
# async def no_comand(message: Message, state: FSMContext):
#     await message.answer("Неизвестная команда\n"
#                          "/main_menu - главное меню\n"
#                          f"state - {await state.get_state()}\n")
