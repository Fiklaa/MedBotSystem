import asyncio

import tg_app
from sql_app import scripts as s
from sql_app import models as m

async def main():
    User_admin = s.User_admin()
    await User_admin.do_disease(flag="upd")
    print(m.Contraindications_to_patient_profile.__tablename__)



if __name__ == '__main__':
    asyncio.run(main())

