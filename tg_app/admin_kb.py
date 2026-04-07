from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

main_menu_admin = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Манипуляции с таблицами", callback_data="cb_tables")],
                                                 [InlineKeyboardButton(text="Просмотор логов", callback_data="cb_logs")]],
                                       resize_keyboard=True)

tables_admin = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Disease_list", callback_data="cb_tables_disease")],
                                                     [InlineKeyboardButton(text="Symptom_list", callback_data="cb_tables_symptom")],
                                                     [InlineKeyboardButton(text="Medicament_list", callback_data="cb_tables_medicament")],
                                                     [InlineKeyboardButton(text="Medicament_class_list", callback_data="cb_tables_med_class")],
                                                     [InlineKeyboardButton(text="Allergies_list", callback_data="cb_tables_allergies")],
                                                     [InlineKeyboardButton(text="Contraindications_list", callback_data="cb_tables_contraindcation")],
                                                     [InlineKeyboardButton(text="Analysis_list", callback_data="cb_tables_analys")],
                                                     [InlineKeyboardButton(text="<- Назад", callback_data="cb_back_main_menu")]],
                                    resize_keyboard=True)

choice_table_disease = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="SELECT - просмотр таблицы", callback_data="cb_tables_disease_sel")],
                                                     [InlineKeyboardButton(text="INSERT - добавление новой записи", callback_data="cb_tables_disease_ins")],
                                                     [InlineKeyboardButton(text="UPDATE - изменение существующей записи", callback_data="cb_tables_disease_upd")],
                                                     [InlineKeyboardButton(text="DELETE - удаление записи из таблицы", callback_data="cb_tables_disease_del")],
                                                     [InlineKeyboardButton(text="<- Назад", callback_data="cb_back_disease")]],
                                    resize_keyboard=True)

rewrite_disease_data = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Ввести заново", callback_data="cb_tables_disease_rewrite")]])

recheck_disease_data = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Проверить данные снова", callback_data="cb_tables_disease_recheck")]])

back_menu_disease = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Вернуться в меню", callback_data="cb_back_main_menu")]])

update_index_disease = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Исправить номер", callback_data="cb_tables_disease_upd")],
                                                             [InlineKeyboardButton(text="Отмена исправления", callback_data="cb_back_main_menu")]])

delete_index_disease = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Исправить номер", callback_data="cb_tables_disease_del")],
                                                             [InlineKeyboardButton(text="Отмена исправления", callback_data="cb_back_main_menu")]])


delete_choice_disease = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Да", callback_data="cb_tables_disease_del_true"),
                                                               InlineKeyboardButton(text="Нет", callback_data="cb_tables_disease_del")]])


