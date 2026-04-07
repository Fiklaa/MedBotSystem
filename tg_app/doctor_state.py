from aiogram.fsm.state import StatesGroup, State


class Analysis_doctor(StatesGroup):
    name = State()
    id_health_prof = State()
    id_analysis = State()
    analysis_summ = State()
    analysis_result = State()
    data_check = State()

class SPL_end(StatesGroup):
    id_treatment = State()
    id_pat = State()
    eff_med = State()
    data_check = State()

class IMT(StatesGroup):
    hieght = State()
    weight = State()


