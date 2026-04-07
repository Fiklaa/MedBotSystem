from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

main_menu_patient = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Аллергии", callback_data="cb_allergies_patient")],
                                                          [InlineKeyboardButton(text="Противопоказания", callback_data="cb_contr_patient")],
                                                          [InlineKeyboardButton(text="Добавить показатели здоровья", callback_data="cb_health_indicators_patient")],
                                                          [InlineKeyboardButton(text="Посмотреть историю анализов", callback_data="cb_analysis_patient")],
                                                          [InlineKeyboardButton(text="Подбор лекарств", callback_data="cb_SPL_patient")]],
                                         resize_keyboard=True)

back_menu_patient = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Вернуться в главное меню", callback_data="cb_back_main_menu_patient")]],
                                         resize_keyboard=True)

# -------------------- Клавиатуры аллергий и противопоказаний ----------------------------------------------------------

allergies_menu_patient = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Посмотреть действующие аллергии", callback_data="cb_sel_allergies_patient")],
                                                               [InlineKeyboardButton(text="Добавить аллергии", callback_data="cb_ins_allergies_patient")],
                                                               [InlineKeyboardButton(text="Удалить аллергии", callback_data="cb_del_allergies_patient")],
                                                               [InlineKeyboardButton(text="Вернуться в главное меню", callback_data="cb_back_main_menu_patient")]],
                                              resize_keyboard=True)

back_allergies_patient = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Вернуться в меню аллергии", callback_data="cb_allergies_patient")]],
                                              resize_keyboard=True)

contr_menu_patient = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Посмотреть действующие противопоказания", callback_data="cb_sel_contr_patient")],
                                                           [InlineKeyboardButton(text="Добавить противопоказания", callback_data="cb_ins_contr_patient")],
                                                           [InlineKeyboardButton(text="Удалить противопоказания", callback_data="cb_del_contr_patient")],
                                                           [InlineKeyboardButton(text="Вернуться в главное меню", callback_data="cb_back_main_menu_patient")]],
                                          resize_keyboard=True)

back_contr_patient = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Вернуться в меню противопоказания", callback_data="cb_contr_patient")]],
                                          resize_keyboard=True)

SPL_menu_patient = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Посмотреть действующие лечения", callback_data="cb_sel_SPL_patient")],
                                                         [InlineKeyboardButton(text="Оставить заявку для подбора", callback_data="cb_ins_SPL_patient")],
                                                         [InlineKeyboardButton(text="Вернуться в главное меню", callback_data="cb_back_main_menu_patient")]],
                                        resize_keyboard=True)
SPL_check = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Начать процедуру подбора", callback_data="cb_SPL_start")],
                                                  [InlineKeyboardButton(text="Вернуться в главное меню", callback_data="cb_back_main_menu_patient")]],
                                 resize_keyboard=True)

SPL_select_after_note = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Посмотреть результат подбора лечения", callback_data="cb_sel_SPL_patient")],
                                                              [InlineKeyboardButton(text="Вернуться в главное меню", callback_data="cb_back_main_menu_patient")]],
                                             resize_keyboard=True)




async def insert_allergies_patient(allergies: list):
    keyboard = InlineKeyboardBuilder()

    for id_num, (num, button) in enumerate(allergies, start=1):
        keyboard.add(InlineKeyboardButton(text=f"{id_num}. {button} (id={num})", callback_data=f"cb_alerg_ins_{num}"))

    keyboard.add(InlineKeyboardButton(text="Вернуться назад", callback_data="cb_allergies_patient"))

    return keyboard.adjust(1).as_markup()


async def delete_allergies_patient(allergies: list):
    keyboard = InlineKeyboardBuilder()

    for id_num, (num, button) in enumerate(allergies, start=1):
        keyboard.add(InlineKeyboardButton(text=f"{id_num}. {button} (id={num})", callback_data=f"cb_alerg_del_{num}"))

    keyboard.add(InlineKeyboardButton(text="Вернуться назад", callback_data="cb_allergies_patient"))

    return keyboard.adjust(1).as_markup()


async def insert_contr_patient(contries: list):
    keyboard = InlineKeyboardBuilder()

    for id_num, (num, button) in enumerate(contries, start=1):
        keyboard.add(InlineKeyboardButton(text=f"{id_num}. {button} (id={num})", callback_data=f"cb_contr_ins_{num}"))

    keyboard.add(InlineKeyboardButton(text="Вернуться назад", callback_data="cb_contr_patient"))

    return keyboard.adjust(1).as_markup()


async def delete_contr_patient(contries: list):
    keyboard = InlineKeyboardBuilder()

    for id_num, (num, button) in enumerate(contries, start=1):
        keyboard.add(InlineKeyboardButton(text=f"{id_num}. {button} (id={num})", callback_data=f"cb_contr_del_{num}"))

    keyboard.add(InlineKeyboardButton(text="Вернуться назад", callback_data="cb_contr_patient"))

    return keyboard.adjust(1).as_markup()



