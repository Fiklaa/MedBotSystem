from aiogram.fsm.state import StatesGroup, State


class Registration(StatesGroup):
    first_name = State()
    last_name = State()
    gender = State()
    birth_date = State()
    phone_num = State()
    data_check = State()

class Health_Indicators(StatesGroup):
    blood_presure_systolic = State()
    blood_presure_diastolic = State()
    heart_rate = State()
    bode_temperature = State()
    oxygen_seturation = State()
    remark_description = State()
    data_check = State()

class SPL(StatesGroup):
    question1 = State()
    question2 = State()
    question3 = State()
    question4 = State()
    question5 = State()
    question6 = State()
    question7 = State()
    question8 = State()
    question9 = State()
    question10 = State()


