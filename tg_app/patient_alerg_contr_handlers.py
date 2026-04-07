from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
import patient_kb

import sql_app as sql


patient_alerg_contr_router = Router()


# ------------- Добавление аллергий --------------------------
@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_ins_1")
async def alerg_1(callback: CallbackQuery):
    await callback.answer()

    await sql.User_patient.insert_allergies(callback.from_user.id, 1)
    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text("Добавлено 'Аллергия на сон'\nВыберите из списка аллергии, которые хотите добавить:\n"
                                     "(не больше 2 шт)\n", reply_markup= await patient_kb.insert_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_ins_2")
async def alerg_2(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_allergies(callback.from_user.id, 2)
    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Аллергия на звук растущей травы'\nВыберите из списка аллергии, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_ins_3")
async def alerg_3(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_allergies(callback.from_user.id, 3)
    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Аллергия на запах старых обещаний'\nВыберите из списка аллергии, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_ins_4")
async def alerg_4(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_allergies(callback.from_user.id, 4)
    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Аллергия на своё отражение'\nВыберите из списка аллергии, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_ins_5")
async def alerg_5(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_allergies(callback.from_user.id, 5)
    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Аллергия на воспоминания'\nВыберите из списка аллергии, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_ins_6")
async def alerg_6(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_allergies(callback.from_user.id, 6)

    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Аллергия на дежавю'\nВыберите из списка аллергии, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_ins_7")
async def alerg_7(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_allergies(callback.from_user.id, 7)

    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Аллергия на правду'\nВыберите из списка аллергии, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_ins_8")
async def alerg_8(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_allergies(callback.from_user.id, 8)

    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Аллергия на цветение жизни'\nВыберите из списка аллергии, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_ins_9")
async def alerg_9(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_allergies(callback.from_user.id, 9)

    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Аллергия на математику'\nВыберите из списка аллергии, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_ins_10")
async def alerg_10(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_allergies(callback.from_user.id, 10)

    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Аллергия на шерсть'\nВыберите из списка аллергии, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_ins_11")
async def alerg_11(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_allergies(callback.from_user.id, 11)

    allergies_list = await sql.User_patient.select_allergies(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Аллергия на запах интернета'\nВыберите из списка аллергии, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_allergies_patient(allergies_list))
#---------- Конец добавления аллергий --------------

# ---------- Удаление аллергий --------------
@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_del_1")
async def alerg_del_1(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_allergies(callback.from_user.id, 1)

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Аллергия на сон'\nВыберите из списка аллергии, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_del_2")
async def alerg_del_2(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_allergies(callback.from_user.id, 2)

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Аллергия на звук растущей травы'\nВыберите из списка аллергии, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_del_3")
async def alerg_del_3(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_allergies(callback.from_user.id, 3)

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Аллергия на запах старых обещаний'\nВыберите из списка аллергии, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_del_4")
async def alerg_del_4(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_allergies(callback.from_user.id, 4)

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Аллергия на своё отражение'\nВыберите из списка аллергии, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_del_5")
async def alerg_del_5(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_allergies(callback.from_user.id, 5)

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Аллергия на воспоминания'\nВыберите из списка аллергии, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_del_6")
async def alerg_del_6(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_allergies(callback.from_user.id, 6)

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Аллергия на дежавю'\nВыберите из списка аллергии, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_del_7")
async def alerg_del_7(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_allergies(callback.from_user.id, 7)

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Аллергия на правду'\nВыберите из списка аллергии, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_del_8")
async def alerg_del_8(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_allergies(callback.from_user.id, 8)

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Аллергия на цветение жизни'\nВыберите из списка аллергии, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_del_9")
async def alerg_del_9(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_allergies(callback.from_user.id, 9)

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Аллергия на математику'\nВыберите из списка аллергии, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_del_10")
async def alerg_del_10(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_allergies(callback.from_user.id, 10)

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено ''Аллергия на шерсть'\nВыберите из списка аллергии, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_allergies_patient(allergies_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_alerg_del_11")
async def alerg_del_11(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_allergies(callback.from_user.id, 11)

    allergies_list = await sql.User_patient.select_delete_allergies(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Аллергия на запах интернета'\nВыберите из списка аллергии, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_allergies_patient(allergies_list))
# --------- Конец удаления аллергий --------------------
# ----------------------------------------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------------------------------------------
# ------------- Добавление противопоказаний --------------------------
@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_1")
async def contr_1(callback: CallbackQuery):
    await callback.answer()

    await sql.User_patient.insert_contr(callback.from_user.id, 1)
    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text("Добавлено 'Хроническая забывчивость'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
                                     "(не больше 2 шт)\n", reply_markup= await patient_kb.insert_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_2")
async def contr_2(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_contr(callback.from_user.id, 2)
    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Непомерная гордыня'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_3")
async def contr_3(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_contr(callback.from_user.id, 3)
    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Состояние «сейчас быстро всё сделаю»'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_4")
async def contr_4(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_contr(callback.from_user.id, 4)
    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Правило пяти секунд'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_5")
async def contr_5(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_contr(callback.from_user.id, 5)
    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Уверенность, кактус излучает ауру недоверия'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_6")
async def contr_6(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_contr(callback.from_user.id, 6)

    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Попытки вспомнить, какой сон ты видел'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_7")
async def contr_7(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_contr(callback.from_user.id, 7)

    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Кролики под кроватью ведут социальную жизнь'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_8")
async def contr_8(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_contr(callback.from_user.id, 8)

    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Попытки установить контакт со спящим котом'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_9")
async def contr_9(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_contr(callback.from_user.id, 9)

    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Принятия решения на основе гороскопа'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_10")
async def contr_10(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_contr(callback.from_user.id, 10)

    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Состояние «я сейчас быстро проверю соцсети»'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_11")
async def contr_11(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_contr(callback.from_user.id, 11)

    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Период осенней хандры'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_ins_12")
async def contr_12(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.insert_contr(callback.from_user.id, 12)

    contr_list = await sql.User_patient.select_contr(callback.from_user.id, flag_ins=True)
    await callback.message.edit_text(
        "Добавлено 'Главный симптом — вселенская лень'\nВыберите из списка противопоказаний, которые хотите добавить:\n"
        "(не больше 2 шт)\n", reply_markup=await patient_kb.insert_contr_patient(contr_list))
#---------- Конец добавления противопоказаний --------------

# ---------- Удаление противопоказаний --------------
@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_1")
async def contr_del_1(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 1)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Хроническая забывчивость''\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_2")
async def contr_del_2(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 2)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Непомерная гордыня'\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_3")
async def contr_del_3(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 3)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Состояние «сейчас быстро всё сделаю»'\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_4")
async def contr_del_4(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 4)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Правило пяти секунд'\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_5")
async def contr_del_5(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 5)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Уверенность, кактус излучает ауру недоверия'\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_6")
async def contr_del_6(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 6)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Попытки вспомнить, какой сон ты видел'\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_7")
async def contr_del_7(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 7)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Кролики под кроватью ведут социальную жизнь'\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_8")
async def contr_del_8(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 8)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Попытки установить контакт со спящим котом'\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_9")
async def contr_del_9(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 9)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Принятия решения на основе гороскопа'\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_10")
async def contr_del_10(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 10)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Состояние «я сейчас быстро проверю соцсети»'\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_11")
async def contr_del_11(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 11)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Период осенней хандры'\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))

@patient_alerg_contr_router.callback_query(F.data == "cb_contr_del_12")
async def contr_del_12(callback: CallbackQuery):
    await callback.answer()
    await sql.User_patient.delete_contr(callback.from_user.id, 12)

    contr_list = await sql.User_patient.select_delete_contr(callback.from_user.id)
    await callback.message.edit_text(
        "Удалено 'Главный симптом — вселенская лень'\nВыберите из списка противопоказаний, которые хотите удалить:\n",
        reply_markup=await patient_kb.delete_contr_patient(contr_list))
# --------- Конец удаления противопоказаний --------------------
