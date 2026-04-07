from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from typing import Union
import admin_kb

import sql_app as sql

admin_router = Router()


@admin_router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(f"Привет {message.from_user.first_name if message.from_user.first_name else ""} "
                         f"{message.from_user.last_name if message.from_user.last_name else ""}!\n"
                         f"/main_menu - главное меню",
                         reply_markup=admin_kb.main_menu_admin)

@admin_router.message(Command("main_menu"))
async def main_menu(message: Message, state: FSMContext):
    await state.clear()
    print(f"DEBUG: User ID: {message.from_user.id}, Chat ID: {message.chat.id}")
    print(f"DEBUG: Текущее состояние state: {await state.get_state()}")
    await message.answer(text="--Главное меню--\n"
                              "Выберите опцию из функций ниже:\n", reply_markup=admin_kb.main_menu_admin)

@admin_router.callback_query(F.data == "cb_back_main_menu")
async def main_menu_back(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.clear()

    await callback.message.answer(text="--Главное меню--\n"
                              "Выберите опцию из функций ниже:\n", reply_markup=admin_kb.main_menu_admin)

@admin_router.callback_query(F.data.in_(["cb_tables", "cb_back_disease"]))
async def tables_do_selecter(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text="Выберите таблицу из списка для манипуляций", reply_markup=admin_kb.tables_admin)

@admin_router.callback_query(F.data == "cb_tables_disease")
async def do_table_disease(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text="Выбрана таблица Disease_list\n"
                                          "Структура:\n"
                                          "-----------------------------------\n"
                                          "ПОЛЕ----ТИП ДАННЫХ----ДОП ИНФОРМАЦИЯ\n"
                                          "-----------------------------------\n"
                                          "id_disease----INT----primary key\n"
                                          "name_disease----VARCHAR(45)\n"
                                          "disease_seriousness----INT----шкала 1-5\n"
                                          "description_disease----VARCHAR(100)----nullable\n"
                                          "-----------------------------------\n"
                                          "Выберите действие:\n",
                                     reply_markup=admin_kb.choice_table_disease)


@admin_router.callback_query(F.data == "cb_logs")
async def show_logs(callback: CallbackQuery):
    await callback.answer()

    logs = await sql.User_admin.see_logs()

    await callback.message.edit_text("Список логов:\n" + "\n".join(logs),
                                     reply_markup=admin_kb.back_menu_disease)









