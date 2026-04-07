import re

from sql_app import models as mod
from sql_app.core_db import async_engine, async_session_factory
from sqlalchemy import URL, text, insert, select, update, delete, func, cast, and_, null, distinct
from sqlalchemy.orm import aliased, contains_eager, joinedload, selectinload

from typing import List, Tuple, Any
import datetime as dt


class User_admin:

    async def do_disease(*args: str | None, flag: str = "sel", sel_id: int = 1):
        """
        flag = sel/ins/upd/del\n
        default = sel\n
        args [sel]: None\n
        args [ins]: str = name_disease, disease_seriousness, description_disease\n
        args [upd]: str | None = id_disease, name_disease, disease_seriousness, description_disease\n
        args [del]: str = id_disease\n
        """
        table = mod.Disease_list
        val: Tuple[str | None] = args
        result = False

        async with async_session_factory() as sess:
            if flag == "ins":
                stmt = insert(table).values({"name_disease": val[0],
                                             "disease_seriousness": val[1],
                                             "description_disease": val[2] if len(val) > 2 else None})
                await sess.execute(stmt)
            elif flag == "upd":
                stmt = update(table).values({"name_disease": val[1],
                                             "disease_seriousness": val[2],
                                             "description_disease": val[3]}).where(table.id_disease == val[0])
                await sess.execute(stmt)
            elif flag == "del":
                stmt = delete(table).where(table.id_disease == sel_id)
                await sess.execute(stmt)
            elif flag == "sel":
                stmt = select(table)
                res_sel = await sess.execute(stmt)
                result = res_sel.scalars().all()
            elif flag == "sel1":
                try:
                    stmt = select(table).where(table.id_disease == sel_id)
                    res_sel1 = await sess.execute(stmt)
                    result = res_sel1.scalars().all()
                except Exception as e:
                    print(str(e))
                    return False
            else:
                return False

            await sess.commit()

        if result:
            return result


    async def do_symptom(self, flag: str = "add"):
        """
        flag = add/upd/del/sel
        default - add
        """

        # if flag == "add":
        #     await sql_func.insert_models()
        # elif flag == "upd":
        #     await sql_func.update_models()
        # elif flag == "del":
        #     await sql_func.delete_models()
        # elif flag == "sel":
        #     await sql_func.select_model()
        # else:
        #     pass

    async def do_medicament(self, flag: str = "add"):
        """
        flag = add/upd/del/sel
        default - add
        """

        # if flag == "add":
        #     await sql_func.insert_models()
        # elif flag == "upd":
        #     await sql_func.update_models()
        # elif flag == "del":
        #     await sql_func.delete_models()
        # elif flag == "sel":
        #     await sql_func.select_model()
        # else:
        #     pass

    async def do_med_class(self, flag: str = "add"):
        """
        flag = add/upd/del/sel
        default - add
        """

        # if flag == "add":
        #     await sql_func.insert_models()
        # elif flag == "upd":
        #     await sql_func.update_models()
        # elif flag == "del":
        #     await sql_func.delete_models()
        # elif flag == "sel":
        #     await sql_func.select_model()
        # else:
        #     pass

    async def do_allergies(self, flag: str = "add"):
        """
        flag = add/upd/del/sel
        default - add
        """

        # if flag == "add":
        #     await sql_func.insert_models()
        # elif flag == "upd":
        #     await sql_func.update_models()
        # elif flag == "del":
        #     await sql_func.delete_models()
        # elif flag == "sel":
        #     await sql_func.select_model()
        # else:
        #     pass

    async def do_contraindications(self, flag: str = "add"):
        """
        flag = add/upd/del/sel
        default - add
        """

        # if flag == "add":
        #     await sql_func.insert_models()
        # elif flag == "upd":
        #     await sql_func.update_models()
        # elif flag == "del":
        #     await sql_func.delete_models()
        # elif flag == "sel":
        #     await sql_func.select_model()
        # else:
        #     pass

    async def do_analyses(self, flag: str = "add"):
        """
        flag = add/upd/del/sel
        default - add
        """

        # if flag == "add":
        #     await sql_func.insert_models()
        # elif flag == "upd":
        #     await sql_func.update_models()
        # elif flag == "del":
        #     await sql_func.delete_models()
        # elif flag == "sel":
        #     await sql_func.select_model()
        # else:
        #     pass

    async def see_logs():
        async with async_session_factory() as sess:

            stmt = (
                select(
                    mod.Patient.first_name,
                    mod.Patient.last_name,
                    mod.Logs.date_log,
                    mod.Logs.action_log
                )
                .select_from(mod.Patient)
                .join(mod.Patient_health_profile, mod.Patient.id_patient == mod.Patient_health_profile.patient_num_id)
                .join(mod.Logs, mod.Patient_health_profile.id_health_profile == mod.Logs.patient_log_id)
                .order_by(mod.Logs.id_log.desc())
                .limit(10)
            )

            result = await sess.execute(stmt)
            rows = list(result.all())
            rows.reverse()
            print(f"{rows=}")
            return [(f"\nИмя = {row[0]}\n"
                     f"Фамилия = {row[1]}\n"
                     f"Дата = {row[2]}\n"
                     f"Действие = {row[3]}\n") for row in rows
            ]





    class Info:
        def __init__(self):
            pass

        async def most_used_medicament(self):
            pass

        async def temp1(self):
            pass

        async def temp2(self):
            pass


class User_patient:

    async def check_registr(check_id: int):
        async with async_session_factory() as sess:
            existing_user = select(mod.Patient).filter(mod.Patient.chat_id == check_id)
            res_ex_user = await sess.execute(existing_user)
            result = res_ex_user.scalars().all()
            await sess.commit()
            return result

    async def insert_patient(new_id, new_first_name, new_last_name, new_gender, new_birth_date, new_phone_num):
        async with async_session_factory() as sess:
            stmt = text("CALL register_patient (:sql_new_chat_id, "
                        ":sql_new_first_name, "
                        ":sql_new_last_name, "
                        ":sql_new_gender, "
                        ":sql_new_birth_date, "
                        ":sql_new_phone_num, "
                        "\"place_holder\")")
            stmt = stmt.bindparams(sql_new_chat_id=new_id,
                                   sql_new_first_name=new_first_name,
                                   sql_new_last_name=new_last_name,
                                   sql_new_gender=new_gender,
                                   sql_new_birth_date=new_birth_date,
                                   sql_new_phone_num=new_phone_num)
            await sess.execute(stmt)
            await sess.commit()


    async def insert_health_indicators(patient_chat_id,
                                       new_blood_presure_systolic,
                                       new_blood_presure_diastolic,
                                       new_heart_rate,
                                       new_bode_temperature,
                                       new_oxygen_seturation,
                                       new_remark_description):
        async with async_session_factory() as sess:
            stmt = (select(mod.Patient)
                    .filter(mod.Patient.chat_id == patient_chat_id)
                    .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt)
            res_patient = tmp.scalars().all()
            print(f"{res_patient=}")
            res_health_profile = res_patient[0].health_profile_rel
            health_profile_id = res_health_profile.id_health_profile
            print(f"{res_health_profile=}\n{health_profile_id=}")

            stmt_new = (insert(mod.Health_indicator_dynamic)
                        .values({"patient_indicator_id":health_profile_id,
                                 "measurement_date":dt.datetime.now(),
                                 "blood_presure_systolic":new_blood_presure_systolic,
                                 "blood_presure_diastolic":new_blood_presure_diastolic,
                                 "heart_rate":new_heart_rate,
                                 "bode_temperature":new_bode_temperature,
                                 "oxygen_seturation":new_oxygen_seturation,
                                 "remark_description":new_remark_description}))
            await sess.execute(stmt_new)
            await sess.commit()

    async def select_allergies(patient_chat_id, flag_ins=False):
        '''
        SELECT allergies_name, allergies_seriousness, allergies_description
        FROM patient
        JOIN patient_health_profile
        ON patient.id_patient = patient_health_profile.patient_num_id
        JOIN patient_health_profile_to_allergies
        ON health_prof_to_alerg = patient_health_profile.id_health_profile
        JOIN allergies_list
        ON alergs_to_health_prof = allergies_list.id_allergies
        WHERE patient.chat_id = :patient_chat_id
        :return:
        '''
        async with async_session_factory() as sess:
            '''
            SELECT allergies_list.id_allergies, allergies_list.allergies_name
            FROM allergies_list
            WHERE allergies_list.id_allergies NOT IN (SELECT allergies_list.id_allergies
                FROM allergies_list
                JOIN patient_health_profile_to_allergies
                ON allergies_list.id_allergies = patient_health_profile_to_allergies.alergs_to_health_prof
                WHERE patient_health_profile_to_allergies.health_prof_to_alerg = 2);
            '''

            stmt = (select(mod.Patient)
                    .filter(mod.Patient.chat_id == patient_chat_id)
                    .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt)
            res_patient = tmp.scalars().all()
            print(f"{res_patient=}")
            health_profile_id = res_patient[0].health_profile_rel.id_health_profile
            print(f"{health_profile_id=}\n")

            if flag_ins:
                subq = (
                    select(mod.Allergies_list.id_allergies)
                    .join(mod.Patient_health_profile_to_allergies)
                    .filter(mod.Patient_health_profile_to_allergies.health_prof_to_alerg == health_profile_id)
                )

                new_stmt = (
                    select(mod.Allergies_list.id_allergies, mod.Allergies_list.allergies_name)
                    .filter(mod.Allergies_list.id_allergies.not_in(subq))
                )

                tmp = await sess.execute(new_stmt)
                alllerg_list = tmp.all()
                print(f"{alllerg_list=}")

                return alllerg_list
            else:
                stmt = (select(mod.Patient)
                        .options(
                            joinedload(mod.Patient.health_profile_rel)
                            .selectinload(mod.Patient_health_profile.allergies_rel)
                            )
                        .filter(mod.Patient.chat_id == patient_chat_id)
                        )

                tmp = await sess.execute(stmt)
                res_patient = tmp.scalars().all()
                print(f"{res_patient=}")
                res_health_profile = res_patient[0].health_profile_rel
                print(f"{res_health_profile=}")
                res_allergies = res_health_profile.allergies_rel
                print(f"{res_allergies=}")
                if res_allergies:
                    return list(map(lambda x: f"Название - {x.allergies_name}\nСтепень серьёзности - {x.allergies_seriousness}\nОписание - {x.allergies_description}\n",  res_allergies))
                else:
                    return ["\nСписок аллергий пуст\n"]

    async def insert_allergies(patient_chat_id, allerg_id_new):
        async with async_session_factory() as sess:
            stmt = (select(mod.Patient)
                    .filter(mod.Patient.chat_id == patient_chat_id)
                    .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt)
            res_patient = tmp.scalars().all()
            print(f"{res_patient=}")
            health_profile_id = res_patient[0].health_profile_rel.id_health_profile
            print(health_profile_id)

            new_stmt = insert(mod.Patient_health_profile_to_allergies).values({"health_prof_to_alerg":health_profile_id,
                                                                              "alergs_to_health_prof":allerg_id_new})

            await sess.execute(new_stmt)
            await sess.commit()

    async def delete_allergies(patient_chat_id, allerg_id_del):
        async with async_session_factory() as sess:
            stmt = (select(mod.Patient)
                    .filter(mod.Patient.chat_id == patient_chat_id)
                    .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt)
            res_patient = tmp.scalars().all()
            print(f"{res_patient=}")
            health_profile_id = res_patient[0].health_profile_rel.id_health_profile
            print(health_profile_id)

            new_stmt = (delete(mod.Patient_health_profile_to_allergies)
                        .filter(
                            and_(mod.Patient_health_profile_to_allergies.health_prof_to_alerg == health_profile_id,
                                 mod.Patient_health_profile_to_allergies.alergs_to_health_prof == allerg_id_del)
                        )
            )

            await sess.execute(new_stmt)
            await sess.commit()

    async def select_delete_allergies(patient_chat_id):
        async with async_session_factory() as sess:
            stmt = (select(mod.Patient)
                    .filter(mod.Patient.chat_id == patient_chat_id)
                    .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt)
            res_patient = tmp.scalars().all()
            print(f"{res_patient=}")
            health_profile_id = res_patient[0].health_profile_rel.id_health_profile
            print(f"{health_profile_id=}\n")

            subq = (
                select(mod.Allergies_list.id_allergies)
                .join(mod.Patient_health_profile_to_allergies)
                .filter(mod.Patient_health_profile_to_allergies.health_prof_to_alerg == health_profile_id)
            )

            new_stmt = (
                select(mod.Allergies_list.id_allergies, mod.Allergies_list.allergies_name)
                .filter(mod.Allergies_list.id_allergies.in_(subq))
            )

            tmp = await sess.execute(new_stmt)
            alllerg_list = tmp.all()
            print(f"{alllerg_list=}")

            return alllerg_list

    async def select_contr(patient_chat_id, flag_ins=False):
        async with async_session_factory() as sess:
            stmt = (select(mod.Patient)
                    .filter(mod.Patient.chat_id == patient_chat_id)
                    .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt)
            res_patient = tmp.scalars().all()
            print(f"{res_patient=}")
            old_health_profile_id = res_patient[0].health_profile_rel.id_health_profile
            print(f"{old_health_profile_id=}\n")

            if flag_ins:
                subq = (
                    select(mod.Contraindications_list.id_contraindications)
                    .join(mod.Contraindications_to_patient_profile)
                    .filter(mod.Contraindications_to_patient_profile.health_profile_id == old_health_profile_id)
                )

                new_stmt = (
                    select(mod.Contraindications_list.id_contraindications, mod.Contraindications_list.name_contraindications)
                    .filter(mod.Contraindications_list.id_contraindications.not_in(subq))
                )

                tmp = await sess.execute(new_stmt)
                contr_list = tmp.all()
                print(f"{contr_list=}")

                return contr_list
            else:
                stmt = (select(mod.Patient)
                        .options(
                            joinedload(mod.Patient.health_profile_rel)
                            .selectinload(mod.Patient_health_profile.contraindications_rel)
                            )
                        .filter(mod.Patient.chat_id == patient_chat_id)
                        )

                tmp = await sess.execute(stmt)
                res_patient = tmp.scalars().all()
                print(f"{res_patient=}")
                res_health_profile = res_patient[0].health_profile_rel
                print(f"{res_health_profile=}")
                res_contr = res_health_profile.contraindications_rel
                print(f"{res_contr=}")
                if res_contr:
                    return list(map(lambda x: f"Название - {x.name_contraindications}\nОписание - {x.desc_contraindications}\n",  res_contr))
                else:
                    return ["\nСписок противопоказаний пуст\n"]

    async def insert_contr(patient_chat_id, contr_id_new):
        async with async_session_factory() as sess:
            stmt = (select(mod.Patient)
                    .filter(mod.Patient.chat_id == patient_chat_id)
                    .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt)
            res_patient = tmp.scalars().all()
            print(f"{res_patient=}")
            old_health_profile_id = res_patient[0].health_profile_rel.id_health_profile
            print(old_health_profile_id)

            new_stmt = insert(mod.Contraindications_to_patient_profile).values({"contraindications_list_id":contr_id_new,
                                                                                "health_profile_id":old_health_profile_id})

            await sess.execute(new_stmt)
            await sess.commit()

    async def delete_contr(patient_chat_id, contr_id_new):
        async with async_session_factory() as sess:
            stmt = (select(mod.Patient)
                    .filter(mod.Patient.chat_id == patient_chat_id)
                    .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt)
            res_patient = tmp.scalars().all()
            print(f"{res_patient=}")
            old_health_profile_id = res_patient[0].health_profile_rel.id_health_profile
            print(old_health_profile_id)

            new_stmt = (delete(mod.Contraindications_to_patient_profile)
                        .filter(
                            and_(mod.Contraindications_to_patient_profile.health_profile_id == old_health_profile_id,
                                 mod.Contraindications_to_patient_profile.contraindications_list_id == contr_id_new)
                        )
            )

            await sess.execute(new_stmt)
            await sess.commit()

    async def select_delete_contr(patient_chat_id):
        async with async_session_factory() as sess:
            stmt = (select(mod.Patient)
                    .filter(mod.Patient.chat_id == patient_chat_id)
                    .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt)
            res_patient = tmp.scalars().all()
            print(f"{res_patient=}")
            old_health_profile_id = res_patient[0].health_profile_rel.id_health_profile
            print(f"{old_health_profile_id=}\n")

            subq = (
                select(mod.Contraindications_list.id_contraindications)
                .join(mod.Contraindications_to_patient_profile)
                .filter(mod.Contraindications_to_patient_profile.health_profile_id == old_health_profile_id)
            )

            new_stmt = (
                select(mod.Contraindications_list.id_contraindications, mod.Contraindications_list.name_contraindications)
                .filter(mod.Contraindications_list.id_contraindications.in_(subq))
            )

            tmp = await sess.execute(new_stmt)
            contr_list = tmp.all()
            print(f"{contr_list=}")

            return contr_list


    async def insert_treatment(chat_id):
        async with async_session_factory() as sess:
            stmt_tmp = (select(mod.Patient)
                        .filter(mod.Patient.chat_id == chat_id)
                        .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt_tmp)
            res_patient = tmp.scalars().all()
            # print(f"{res_patient=}")
            res_health_profile = res_patient[0].health_profile_rel
            health_profile_id = res_health_profile.id_health_profile
            # print(f"{res_health_profile=}\n{health_profile_id=}")

            stmt = insert(mod.Treatments_history).values({
                "id_patient_health_profile": health_profile_id,
                "assignment_date": dt.datetime.now(),
                "status_treatment": "PREPROCESSING",
                "result_efficiency": None})

            await sess.execute(stmt)
            await sess.commit()

    async def select_message_queue():
        async with async_session_factory() as sess:
            stmt = (
                select(mod.Telegram_message_queue)
                .filter(
                    and_(
                        mod.Telegram_message_queue.status == "pending",
                        mod.Telegram_message_queue.message_text == "Новая запись в лечение:treatment_process"
                    )
                )
            )

            tmp = await sess.execute(stmt)
            msg = tmp.scalars().all()

            return msg


    async def sel_chat(chat_pat):
        async with async_session_factory() as sess:
            stmt = (
                select(mod.Patient.chat_id)
                .join(mod.Patient.health_profile_rel)
                .filter(mod.Patient_health_profile.id_health_profile == chat_pat)
            )

            tmp = await sess.execute(stmt)

            return tmp.scalars().all()

    async def update_msg(msg_id):
        async with async_session_factory() as sess:
            stmt = (
                update(mod.Telegram_message_queue)
                .values({"status":"processed",
                         "sent_at":func.now()})
                .filter(mod.Telegram_message_queue.id_message == msg_id)
            )

            await sess.execute(stmt)
            await sess.commit()

    async def select_treatnment_all(chat_id):
        async with async_session_factory() as sess:
            stmt_tmp = (select(mod.Patient)
                        .filter(mod.Patient.chat_id == chat_id)
                        .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt_tmp)
            res_patient = tmp.scalars().all()
            # print(f"{res_patient=}")
            res_health_profile = res_patient[0].health_profile_rel
            health_profile_id = res_health_profile.id_health_profile
            # print(f"{res_health_profile=}\n{health_profile_id=}")

            stmt = (
                select(mod.Treatments_history.assignment_date,
                       mod.Treatments_history.status_treatment,
                       mod.Disease_list.name_disease,
                       mod.Medicament_list.name_medicament,
                       mod.Medicament_selection_system.med_lab_has_on_stock,
                       mod.Treatments_history.result_efficiency)
                .join(mod.Treatments_history.selection_system_rel)
                .join(mod.Medicament_selection_system.disease_define_rel)
                .join(mod.Medicament_selection_system.medicament_define_rel)
                .filter(mod.Treatments_history.id_patient_health_profile == health_profile_id)
            )

            tmp2 = await sess.execute(stmt)
            res_treatnment = tmp2.all()
            print(f"    {res_treatnment=}")

            if tmp2:
                return list(
                    map(lambda x: f"Лечение от {x[0]}\n"
                                  f"Статус - {x[1]}\n"
                                  f"Диагноз (болезнь) - {x[2]}\n"
                                  f"Лекарство - {x[3]}\n"
                                  f"Есть на складе - {"Да" if x[4] else "Нет"}\n"
                                  + (f"Эффективность лечения - {x[5]}\n" if x[5] else ""),
                        res_treatnment))
            else:
                return ["\nСписок назначенных лечений пуст\n"]

    async def select_analysis(chat_id):
        async with async_session_factory() as sess:
            stmt_tmp = (select(mod.Patient)
                        .filter(mod.Patient.chat_id == chat_id)
                        .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt_tmp)
            res_patient = tmp.scalars().all()
            # print(f"{res_patient=}")
            res_health_profile = res_patient[0].health_profile_rel
            health_profile_id = res_health_profile.id_health_profile
            # print(f"{res_health_profile=}\n{health_profile_id=}")

            stmt = (
                select(mod.Analysis_list.analysis_name,
                       mod.Analysis_list.analysis_code,
                       mod.Analysis_list.analysis_category,
                       mod.Med_analysis_history.analysis_summary,
                       mod.Med_analysis_history.analysis_date,
                       mod.Med_analysis_history.analysis_result
                       )
                .select_from(mod.Med_analysis_history)
                .join(mod.Med_analysis_history.analysis_rel)
                .filter(mod.Med_analysis_history.patient_health_profile == health_profile_id)
            )

            tmp2 = await sess.execute(stmt)
            res_analysis = tmp2.all()
            print(f"    {res_analysis=}")

            if tmp2:
                return list(
                    map(lambda x: f"Анализ от {x[0]} ({x[1]})\n"
                                  f"Категория анализа - {x[2]}\n"
                                  f"Дата проведения - {x[4]}\n"
                                  f"Описание - {x[3]}\n"
                                  f"Результат анализа - {x[5]}\n",
                        res_analysis))
            else:
                return ["\nСписок анализов пуст\n"]






'''

med_analysis_history

treatments_history
medicament_selection_system
'''

class User_doctor:
    async def select_patient(patient_prof_id=0, flag_solo=False):
        async with async_session_factory() as sess:
            if not flag_solo:
                stmt = (select(mod.Patient.last_name,
                              mod.Patient.first_name,
                              mod.Patient_health_profile.id_health_profile)
                        .join(mod.Patient_health_profile))

                tmp = await sess.execute(stmt)

                result = tmp.all()

                # print(f"{result=}")

                if result:
                    return list(
                        map(lambda x: f"ФИО - {x[0]} {x[1]}\nID профиля - {x[2]}\n",
                            result))
                else:
                    return ["\nСписок пациентов пуст\n"]
            else:
                stmt = (select(mod.Patient.last_name, mod.Patient.first_name)
                        .join(mod.Patient_health_profile)
                        .filter(mod.Patient_health_profile.id_health_profile == patient_prof_id)
                        )

                tmp = await sess.execute(stmt)
                result = tmp.all()
                # print(f"{result=}")
                if result:
                    return list(
                        map(lambda x: f"ФИО - {x[0]} {x[1]}\n",
                            result))
                else:
                    return ["\nСписок пациентов пуст\n"]

    async def select_all_analysis():
        async with async_session_factory() as sess:
            stmt = (select(mod.Analysis_list.analysis_name, mod.Analysis_list.analysis_category, mod.Analysis_list.analysis_code))
            tmp = await sess.execute(stmt)
            result = tmp.all()

            return list(map(lambda x: f"{x[0]} - {x[1]} ({x[2]})\n", result))

    async def insert_analysis_history(health_prof, type, summ, res):
        async with async_session_factory() as sess:
            stmt = (
                insert(mod.Med_analysis_history)
                .values({"patient_health_profile":health_prof,
                         "analysis_type": type,
                         "analysis_summary": summ,
                         "analysis_date": dt.datetime.now(),
                         "analysis_result": res})
            )

            await sess.execute(stmt)
            await sess.commit()

    async def select_analysis_history():
        async with async_session_factory() as sess:
            stmt = (select(
                mod.Patient.last_name,
                mod.Patient.first_name,
                mod.Analysis_list.analysis_name,
                mod.Med_analysis_history.analysis_date,
                mod.Med_analysis_history.analysis_summary,
                mod.Med_analysis_history.analysis_result
                )
                .join(mod.Med_analysis_history.analysis_rel)  # Используем relationship
                .join(mod.Med_analysis_history.health_profile_rel)  # Используем relationship
                .join(mod.Patient_health_profile.patient_rel)
            )

            tmp = await sess.execute(stmt)

            result = tmp.all()

            print(f"{result=}")
            if result:
                return list(
                    map(lambda x: f"ФИО - {x.last_name} {x.first_name}\n"
                                  f"Анализ - {x.analysis_name}\n"
                                  f"Дата - {x.analysis_date}\n"
                                  f"Описание - {x.analysis_summary}\n"
                                  f"Результат - {x.analysis_result}\n",
                        result))
            else:
                return ["\nСписок пациентов пуст\n"]

    async def select_health_indicators():
        async with async_session_factory() as sess:
            stmt = (
                select(mod.Patient.last_name,
                       mod.Patient.first_name,
                       mod.Health_indicator_dynamic.measurement_date,
                       mod.Health_indicator_dynamic.blood_presure_systolic,
                       mod.Health_indicator_dynamic.blood_presure_diastolic,
                       mod.Health_indicator_dynamic.heart_rate,
                       mod.Health_indicator_dynamic.bode_temperature,
                       mod.Health_indicator_dynamic.oxygen_seturation,
                       mod.Health_indicator_dynamic.remark_description
                       )
                .join(mod.Health_indicator_dynamic.health_profile_rel)
                .join(mod.Patient_health_profile.patient_rel)
                .limit(10)
            )

            tmp = await sess.execute(stmt)

            result = tmp.all()

            print(f"{result=}")

            col_names_rus = ["АД верхнее",
                         "АД нижнее",
                         "ЧСС",
                         "Температура тела",
                         "Кислород в крови (%)",
                         "Доп. описание"]

            result_list = list(map(
                lambda x: f"\nФИО - {x[0]} {x[1]}\n"
                          f"Дата - {x[2]}\n"
                          + '@'.join([f"{col_names_rus[i-3]} - {val}" if val is not None else "" for i, val in enumerate(x[3:9], start=3)])
                          + "\n",
                result
            ))
            # print(result_list)
            result_list = [re.sub(r'\n@+', '\n', tmp_text) for tmp_text in result_list]
            result_list = [re.sub(r'@+', '\n', tmp_text) for tmp_text in result_list]
            # print(result_list)

            if result:
                return result_list
            else:
                return ["\nСписок индикаторов здоровья пуст\n"]

    async def select_message_queue():
        async with async_session_factory() as sess:
            stmt = (
                select(mod.Telegram_message_queue)
                .filter(
                    and_(
                        mod.Telegram_message_queue.status == "pending",
                        mod.Telegram_message_queue.message_text == "Новая запись в лечение:PREPROCESSING"
                    )
                )
            )

            tmp = await sess.execute(stmt)
            msg = tmp.scalars().all()

            return msg

    async def update_msg(msg_id):
        async with async_session_factory() as sess:
            stmt = (
                update(mod.Telegram_message_queue)
                .values({"status":"processed",
                         "sent_at":func.now()})
                .filter(mod.Telegram_message_queue.id_message == msg_id)
            )

            await sess.execute(stmt)
            await sess.commit()


    async def select_names(pat_caht_id):
        async with async_session_factory() as sess:
            stmt = (
                select(mod.Patient.last_name, mod.Patient.first_name)
                .filter(mod.Patient.chat_id == pat_caht_id)
            )

            tmp = await sess.execute(stmt)
            return tmp.all()

    async def select_disease_names(list_of_dis):
        async with async_session_factory() as sess:
            stmt = (
                select(mod.Disease_list.name_disease)
                .filter(mod.Disease_list.id_disease.in_(list_of_dis))
            )

            tmp = await sess.execute(stmt)
            return tmp.scalars().all()

    async def select_med_names(list_of_med):
        async with async_session_factory() as sess:
            stmt = (
                select(mod.Medicament_list.name_medicament, mod.Medicament_class_list.med_class_name)
                .join(mod.Medicament_list.med_class_rel)
                .filter(mod.Medicament_list.id_medicament.in_(list_of_med))
            )

            tmp = await sess.execute(stmt)
            return tmp.all()

    async def select_contr_names(list_of_contr):
        async with async_session_factory() as sess:
            stmt = (
                select(mod.Contraindications_list.name_contraindications)
                .filter(mod.Contraindications_list.id_contraindications.in_(list_of_contr))
            )

            tmp = await sess.execute(stmt)
            return tmp.all()

    async def select_alerg_names(list_of_alergs):
        async with async_session_factory() as sess:
            stmt = (
                select(mod.Allergies_list.allergies_name)
                .filter(mod.Allergies_list.id_allergies.in_(list_of_alergs))
            )

            tmp = await sess.execute(stmt)
            return tmp.all()

    async def insert_SPL(id_dis, id_med, pat_chat_id):
        async with async_session_factory() as sess:

            stmt = text("CALL `mydb`.`InsertMedicationSPL`(:new_disease, :new_medication, :new_chat)")
            stmt = stmt.bindparams(new_disease=id_dis,
                                   new_medication=id_med,
                                   new_chat=pat_chat_id)
            await sess.execute(stmt)
            await sess.commit()

    async def select_treatment_history():
        async with async_session_factory() as sess:
            stmt = (
                select(mod.Treatments_history)
            )

            stmt = (
                select(mod.Patient.last_name,
                       mod.Patient.first_name,
                       mod.Treatments_history.id_treatment,
                       mod.Treatments_history.assignment_date,
                       mod.Treatments_history.status_treatment,
                       mod.Disease_list.name_disease,
                       mod.Medicament_list.name_medicament,
                       mod.Treatments_history.result_efficiency)
                .join(mod.Treatments_history.selection_system_rel)
                .join(mod.Medicament_selection_system.disease_define_rel)
                .join(mod.Medicament_selection_system.medicament_define_rel)
                .join(mod.Treatments_history.health_profile_rel)
                .join(mod.Patient_health_profile.patient_rel)
            )

            tmp2 = await sess.execute(stmt)
            res_treatnment = tmp2.all()
            print(f"    {res_treatnment=}")

            if tmp2:
                return list(
                    map(lambda x: f"ФИО - {x[0]} {x[1]}\n"
                                  f"ID лечения - {x[2]}\n"
                                  f"Лечение от {x[3]}\n"
                                  f"Статус - {x[4]}\n"
                                  f"Диагноз (болезнь) - {x[5]}\n"
                                  f"Лекарство - {x[6]}\n"
                        + (f"Эффективность лечения - {x[7]}\n" if x[7] else ""),
                        res_treatnment))
            else:
                return ["\nСписок назначенных лечений пуст\n"]

    async def update_treatment(treat_id, eff_med):
        async with async_session_factory() as sess:
            stmt = (
                update(mod.Treatments_history)
                .values({"status_treatment":"COMPLETED",
                         "result_efficiency":eff_med
                })
                .filter(mod.Treatments_history.id_treatment == treat_id)
            )

            await sess.execute(stmt)
            await sess.commit()

    async def cal_imt(h, w):
        async with async_session_factory() as sess:
            stmt_text = text("SELECT calculate_imt(:weight_new, :height_new) AS imt")
            stmt_text = stmt_text.bindparams(
                height_new=h,
                weight_new=w
            )
            tmp = await sess.execute(stmt_text)
            return tmp.all()

    async def cal_res_avg_dis():
        async with async_session_factory() as sess:
            stmt_text = text("SELECT calculate_avg_dis_seriosness() AS imt")
            tmp = await sess.execute(stmt_text)
            return tmp.all()

    async def range_treatment():
        async with async_session_factory() as sess:
            stmt_text = text("""
                             SELECT id_patient_health_profile,
                             patient.last_name,
                             patient.first_name,
                             COUNT(*) as treatments_count,
                             ROW_NUMBER() OVER (ORDER BY COUNT(*) DESC) as rank_by_treatments
                             FROM treatments_history
                             JOIN patient_health_profile
                             ON treatments_history.id_patient_health_profile = patient_health_profile.id_health_profile
                             JOIN patient
                             ON patient.id_patient = patient_health_profile.patient_num_id
                             GROUP BY id_patient_health_profile
                             ORDER BY treatments_count DESC;
            """)
            tmp = await sess.execute(stmt_text)

            res_treatnment = tmp.all()

            if tmp:
                return list(
                    map(lambda x: f"ID - {x[0]}\n"
                                  f"ФИО - {x[1]} {x[2]}\n"
                                  f"Кол-во лечений - {x[3]}\n"
                                  f"Рейтинг -  {x[4]}\n", res_treatnment))
            else:
                return ["\nСписок назначенных лечений пуст\n"]

    async def avg_indicators():
        async with async_session_factory() as sess:
            stmt = text("""
                        SELECT 
                        COUNT(DISTINCT patient_indicator_id) as total_patients,
                        COUNT(*) as total_measurements,
                        120 as systolic_norm,
                        AVG(blood_presure_systolic) as avg_systolic,
                        AVG(blood_presure_systolic) - 120 as systolic_deviation,
                        ROUND((AVG(blood_presure_systolic) - 120) * 100.0 / 120, 2) as systolic_deviation_percent,
                        80 as diastolic_norm,
                        AVG(blood_presure_diastolic) as avg_diastolic,
                        AVG(blood_presure_diastolic) - 80 as diastolic_deviation,
                        ROUND((AVG(blood_presure_diastolic) - 80) * 100.0 / 80, 2) as diastolic_deviation_percent,
                        72 as heart_rate_norm,
                        AVG(heart_rate) as avg_heart_rate,
                        AVG(heart_rate) - 72 as heart_rate_deviation,
                        ROUND((AVG(heart_rate) - 72) * 100.0 / 72, 2) as heart_rate_deviation_percent,
                        36.6 as temperature_norm,
                        AVG(bode_temperature) as avg_temperature,
                        AVG(bode_temperature) - 36.6 as temperature_deviation,
                        ROUND((AVG(bode_temperature) - 36.6) * 100.0 / 36.6, 2) as temperature_deviation_percent,
                        98 as oxygen_norm,
                        AVG(oxygen_seturation) as avg_oxygen_saturation,
                        AVG(oxygen_seturation) - 98 as oxygen_deviation,
                        ROUND((AVG(oxygen_seturation) - 98) * 100.0 / 98, 2) as oxygen_deviation_percent
                        FROM health_indicator_dynamic;
            """)

            tmp = await sess.execute(stmt)

            res_treatnment = tmp.all()

            field_names = [
                "Общее количество пациентов",
                "Всего измерений",
                "Норма верхнего АД",
                "Среднее верхнее АД",
                "Отклонение верхнего АД (мм рт.ст.)",
                "Отклонение верхнего АД (%)",
                "Норма нижнего АД",
                "Среднее нижнего АД",
                "Отклонение нижнего давления (мм рт.ст.)",
                "Отклонение нижнего АД (%)",
                "Норма сердечного ритма",
                "Средний ЧСС",
                "Отклонение сердечного ритма (уд/мин)",
                "Процент отклонения сердечного ритма",
                "Норма температуры тела",
                "Средняя температура тела",
                "Отклонение температуры тела (C)",
                "Процент отклонения температуры тела (%)",
                "Норма насыщения кислородом",
                "Среднее насыщения кислородом",
                "Отклонение насыщения кислородом (%)",
                "Процент отклонения насыщения кислородом"
            ]


            return list(map(lambda i: f"{field_names[i]} - {res_treatnment[0][i]}", range(len(field_names))))

    async def avg_eff_med():
        async with async_session_factory() as sess:
            stmt = text(
                """
                SELECT
                    COUNT(*) AS total_treatment,
                    AVG(result_efficiency) AS avg_eff
                FROM
                    treatments_history;
                """
            )

            tmp = await sess.execute(stmt)

            res_eff = tmp.all()

            return [res_eff[0][0], res_eff[0][1]]

    async def most_popular_contr():
        async with async_session_factory() as sess:
            stmt = text(
                """
                SELECT contraindications_list.name_contraindications, COUNT(contraindications_list.id_contraindications) AS contr_count
                FROM contraindications_list
                JOIN contraindications_to_patient_profile
                ON contraindications_list.id_contraindications = contraindications_to_patient_profile.contraindications_list_id
                JOIN patient_health_profile
                ON contraindications_to_patient_profile.health_profile_id = patient_health_profile.id_health_profile
                JOIN patient
                ON patient_health_profile.patient_num_id = patient.id_patient
                WHERE patient.gender = "М"
                GROUP BY contraindications_list.name_contraindications
                ORDER BY contr_count DESC;
                """
            )

            tmp = await sess.execute(stmt)

            res_eff = tmp.all()

            return list(
                    map(lambda x: f"{x[0]} - {x[1]}\n"
                                  , res_eff))

    '''
    SELECT 
    id_patient_health_profile,
    patient.last_name,
    patient.first_name,
    COUNT(*) as treatments_count,
    ROW_NUMBER() OVER (ORDER BY COUNT(*) DESC) as rank_by_treatments
FROM treatments_history
JOIN patient_health_profile
ON treatments_history.id_patient_health_profile = patient_health_profile.id_health_profile
JOIN patient
ON patient.id_patient = patient_health_profile.patient_num_id
GROUP BY id_patient_health_profile
ORDER BY treatments_count DESC;'''


class User_SPL:

    async def select_medicament(dis: int):
        async with async_session_factory() as sess:
            stmt = (
                select(distinct(mod.Medicament_list.id_medicament), mod.Medicament_list.name_medicament)
                .join(mod.Medicament_list.symptom_rel)
                .join(mod.Symptom_list.disease_rel)
                .filter(mod.Disease_list.id_disease == dis)
            )

            tmp = await sess.execute(stmt)
            result = tmp.all()

            print(result)

            return result

    async def select_contr(chat_id: int):
        async with async_session_factory() as sess:
            stmt_tmp = (select(mod.Patient)
                    .filter(mod.Patient.chat_id == chat_id)
                    .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt_tmp)
            res_patient = tmp.scalars().all()
            #print(f"{res_patient=}")
            res_health_profile = res_patient[0].health_profile_rel
            health_profile_id = res_health_profile.id_health_profile
            #print(f"{res_health_profile=}\n{health_profile_id=}")

            stmt = (
                select(mod.Contraindications_list.id_contraindications)
                .join(mod.Patient_health_profile.contraindications_rel)
                .filter(mod.Patient_health_profile.id_health_profile == health_profile_id)
            )

            tmp2 = await sess.execute(stmt)

            contr_result = tmp2.scalars().all()

            print(contr_result)

            return contr_result

    async def select_alerg(chat_id):
        async with async_session_factory() as sess:
            stmt_tmp = (select(mod.Patient)
                    .filter(mod.Patient.chat_id == chat_id)
                    .options(joinedload(mod.Patient.health_profile_rel)))

            tmp = await sess.execute(stmt_tmp)
            res_patient = tmp.scalars().all()
            res_health_profile = res_patient[0].health_profile_rel
            health_profile_id = res_health_profile.id_health_profile

            stmt = (
                select(mod.Allergies_list.id_allergies)
                .join(mod.Patient_health_profile.allergies_rel)
                .filter(mod.Patient_health_profile.id_health_profile == health_profile_id)
            )

            tmp2 = await sess.execute(stmt)

            alerg_result = tmp2.scalars().all()

            print(alerg_result)

            return alerg_result


    async def result_medication_selection(list_med, list_contr, list_alerg):
        async with async_session_factory() as sess:
            stmt = (
                select(
                    distinct(mod.Medicament_list.id_medicament),
                    mod.Medicament_list.name_medicament
                )
                .join(mod.Medicament_list.allergies_rel)
                .join(mod.Medicament_list.contraindications_rel)
                .where(
                    mod.Medicament_list.id_medicament.in_(list_med),
                    mod.Allergies_list.id_allergies.notin_(list_alerg),
                    mod.Contraindications_list.id_contraindications.notin_(list_contr)
                )
            )

            tmp = await sess.execute(stmt)

            result = tmp.all()

            print(f"{result=}")
            if result:
                return result
            else:
                return [("Список подходящих лекрств пуст", "\n")]
















