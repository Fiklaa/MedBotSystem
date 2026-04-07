from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

main_menu_doctor = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Обработка анализов", callback_data="cb_analysis")],
                                                         [InlineKeyboardButton(text="Просмотр истории лечения", callback_data="cb_sel_treatment_history")],
                                                         [InlineKeyboardButton(text="Просмотр показателей здоровья", callback_data="cb_sel_health_indicators")],
                                                         [InlineKeyboardButton(text="Функциональная панель", callback_data="cb_func_panel")]],
                                        resize_keyboard=True)

analysis_menu_doctor = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Просмтор пациетов", callback_data="cb_sel_analysis_patient")],
                                                             [InlineKeyboardButton(text="Добавить анализы", callback_data="cb_ins_analysis")],
                                                             [InlineKeyboardButton(text="Просмтор последних анализов", callback_data="cb_sel_analysis")],
                                                             [InlineKeyboardButton(text="Вернуться в меню", callback_data="cb_main_menu_back_doctor")]],
                                            resize_keyboard=True)

back_menu_analysis_doctor = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Вернуться обратно в меню", callback_data="cb_analysis")]],
                                         resize_keyboard=True)

back_menu_doctor = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Вернуться в главное меню", callback_data="cb_main_menu_back_doctor")]],
                                         resize_keyboard=True)

menu_SPL = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Подтвердить результат", callback_data="cb_confirm_SPL")],
                                                 [InlineKeyboardButton(text="Выбрать лекарство вручную", callback_data="cb_apply_SPL")]],
                                resize_keyboard=True)

end_SPL = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Закончить лечение пациента", callback_data="cb_SPL_end")],
                                                [InlineKeyboardButton(text="Вернуться в главное меню", callback_data="cb_main_menu_back_doctor")]],
                               resize_keyboard=True)

func_panel = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Функции подсчёта", callback_data="cb_func_calculate")],
                                                   [InlineKeyboardButton(text="Исследовательские функции", callback_data="cb_func_explore")],
                                                   [InlineKeyboardButton(text="Функции проверки", callback_data="cb_func_check")],
                                                   [InlineKeyboardButton(text="Вернуться в главное меню", callback_data="cb_main_menu_back_doctor")]],
                               resize_keyboard=True)

func_panel_1 = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Вычислить ИМТ", callback_data="cb_func_calculate_1")],
                                                     [InlineKeyboardButton(text="Оценить степень\nсерьёзности пациента", callback_data="cb_func_calculate_2")],
                                                     [InlineKeyboardButton(text="Вернуться назад", callback_data="cb_func_panel")]],
                               resize_keyboard=True)

func_panel_2 = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Ранжирование по кол-ву лечения", callback_data="cb_func_explore_1")],
                                                     [InlineKeyboardButton(text="Средне отклонение от нормы\nв параметрах здоровья", callback_data="cb_func_explore_2")],
                                                     [InlineKeyboardButton(text="Вернуться назад", callback_data="cb_func_panel")]],
                               resize_keyboard=True)

func_panel_3 = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Проверить эффективность СПЛ", callback_data="cb_func_check_1")],
                                                     [InlineKeyboardButton(text="Самые популярные противопоказания у \"М\" пациентов", callback_data="cb_func_check_2")],
                                                     [InlineKeyboardButton(text="Вернуться назад", callback_data="cb_func_panel")]],
                               resize_keyboard=True)

return_func = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Вернуться меню функций", callback_data="cb_func_panel")]],
                                         resize_keyboard=True)
async def analysis_selection(analysis: list):
    keyboard = InlineKeyboardBuilder()

    for id_num, one_st in enumerate(analysis, start=1):
        keyboard.add(InlineKeyboardButton(text=f"{id_num}. {one_st}", callback_data=f"cb_analysis_ins_{id_num}"))

    return keyboard.adjust(1).as_markup()