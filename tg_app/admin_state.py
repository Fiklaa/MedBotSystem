from aiogram.fsm.state import StatesGroup, State

class Disease_ins(StatesGroup):
    name_disease = State()
    disease_seriousness = State()
    description_disease = State()
    data_check = State()

class Disease_upd(StatesGroup):
    prev_record = ""
    id_disease = State()
    name_disease = State()
    disease_seriousness = State()
    description_disease = State()
    data_check = State()

class Disease_del(StatesGroup):
    id_disease = State()
    check = State()
