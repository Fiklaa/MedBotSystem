import datetime as dt
from sqlalchemy import (Integer, String, DateTime, Date, Time, DECIMAL, Boolean,
                        TIMESTAMP, Float, BigInteger, Text)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy import MetaData, ForeignKey, text, func
from typing import Optional, List


class Base(DeclarativeBase, AsyncAttrs):
    repr_cols_num = 3
    repr_cols = tuple()

    def __repr__(self):
        """Relationships не используются в repr(), т.к. могут вести к неожиданным подгрузкам"""
        cols = []
        for idx, col in enumerate(self.__table__.columns.keys()):
            if col in self.repr_cols or idx < self.repr_cols_num:
                cols.append(f"{col}={getattr(self, col)}")

        return f"<class {self.__class__.__name__} {', '.join(cols)}>"

class Telegram_message_queue(Base):
    __tablename__ = "Telegram_message_queue"
    __table_args__ = {'schema': 'mydb'}

    id_message: Mapped[int] = mapped_column(Integer, primary_key=True)
    health_prof_id: Mapped[int] = mapped_column(Integer)
    message_text: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(45))
    created_at: Mapped[dt.date] = mapped_column(TIMESTAMP, default=func.now())
    sent_at: Mapped[dt.date | None] = mapped_column(TIMESTAMP, nullable=True)

class Patient(Base):
    __tablename__ = "Patient"
    __table_args__ = {'schema': 'mydb'}

    id_patient: Mapped[int] = mapped_column(Integer, primary_key=True)
    chat_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    first_name: Mapped[str] = mapped_column(String(45))
    last_name: Mapped[str] = mapped_column(String(45))
    gender: Mapped[str] = mapped_column(String(1))
    birth_date: Mapped[dt.date] = mapped_column(Date)
    phone_num: Mapped[str | None] = mapped_column(String(15), nullable=True)

    health_profile_rel: Mapped["Patient_health_profile"] = relationship(back_populates="patient_rel")


class Symptom_list(Base):
    __tablename__ = "Symptom_list"
    __table_args__ = {'schema': 'mydb'}

    id_symptom: Mapped[int] = mapped_column(Integer, primary_key=True)
    name_symptom: Mapped[str] = mapped_column(String(45))
    symptom_seriousness: Mapped[int] = mapped_column(Integer)
    description_symptom: Mapped[str | None] = mapped_column(String(100), nullable=True)

    disease_rel: Mapped[List["Disease_list"]] = relationship(back_populates="symptom_rel", secondary="mydb.Symptom_to_disease")
    medicament_rel: Mapped[List["Medicament_list"]] = relationship(back_populates="symptom_rel", secondary="mydb.Med_to_sympt")

class Disease_list(Base):
    __tablename__ = "Disease_list"
    __table_args__ = {'schema': 'mydb'}

    id_disease: Mapped[int] = mapped_column(Integer, primary_key=True)
    name_disease: Mapped[str] = mapped_column(String(45))
    disease_seriousness: Mapped[int] = mapped_column(Integer)
    description_disease: Mapped[str | None] = mapped_column(String(100), nullable=True)

    symptom_rel: Mapped[List["Symptom_list"]] = relationship(back_populates="disease_rel", secondary="mydb.Symptom_to_disease")
    selection_system_rel: Mapped[List["Medicament_selection_system"]] = relationship(back_populates="disease_define_rel")

class Medicament_class_list(Base):
    __tablename__ = "Medicament_class_list"
    __table_args__ = {'schema': 'mydb'}

    id_med_class: Mapped[int] = mapped_column(Integer, primary_key=True)
    med_class_name: Mapped[str] = mapped_column(String(45))
    med_class_disc: Mapped[str] = mapped_column(String(100), nullable=True)

    medicament_rel: Mapped[List["Medicament_list"]] = relationship(back_populates="med_class_rel")



class Medicament_list(Base):
    __tablename__ = "Medicament_list"
    __table_args__ = {'schema': 'mydb'}

    id_medicament: Mapped[int] = mapped_column(Integer, primary_key=True)
    name_medicament: Mapped[str] = mapped_column(String(45))
    class_medicament: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Medicament_class_list.id_med_class"))
    price_medicament: Mapped[int] = mapped_column(Integer)

    allergies_rel: Mapped[List["Allergies_list"]] = relationship(back_populates="medicament_rel", secondary="mydb.Alergic_reaction_on_medicament")
    factory_rel: Mapped["Medicament_factory"] = relationship(back_populates="medicament_rel")
    interaction1_rel: Mapped[List["Medicament_interaction"]] = relationship(back_populates="medicament1_rel",
                                                                            foreign_keys="[Medicament_interaction.medicament_id_1]")
    interaction2_rel: Mapped[List["Medicament_interaction"]] = relationship(back_populates="medicament2_rel",
                                                                            foreign_keys="[Medicament_interaction.medicament_id_2]")
    contraindications_rel: Mapped[List["Contraindications_list"]] = relationship(back_populates="medicament_rel", secondary="mydb.Contraindications_to_medicament")
    selection_system_rel: Mapped[List["Medicament_selection_system"]] = relationship(back_populates="medicament_define_rel")
    med_lab_rel: Mapped["Med_lab_stock"] = relationship(back_populates="medicament_rel")
    med_class_rel: Mapped["Medicament_class_list"] = relationship(back_populates="medicament_rel")
    symptom_rel: Mapped[List["Symptom_list"]] = relationship(back_populates="medicament_rel", secondary="mydb.Med_to_sympt")



class Med_lab_stock(Base):
    __tablename__ = "Med_lab_stock"
    __table_args__ = {'schema': 'mydb'}

    id_num: Mapped[int] = mapped_column(Integer, primary_key=True)
    medicament_id: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Medicament_list.id_medicament"))
    has_on_stock: Mapped[bool] = mapped_column(Boolean, default=True)

    selection_system_rel: Mapped[List["Medicament_selection_system"]] = relationship(back_populates="med_lab_rel")
    medicament_rel: Mapped["Medicament_list"] = relationship(back_populates="med_lab_rel")


class Patient_health_profile(Base):
    __tablename__ = "Patient_health_profile"
    __table_args__ = {'schema': 'mydb'}

    id_health_profile: Mapped[int] = mapped_column(Integer, primary_key=True)
    patient_num_id: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Patient.id_patient"))
    health_summary: Mapped[str] = mapped_column(String(100))

    indicators_rel: Mapped[List["Health_indicator_dynamic"]] = relationship(back_populates="health_profile_rel")
    analysis_history_rel: Mapped[List["Med_analysis_history"]] = relationship(back_populates="health_profile_rel")
    allergies_rel: Mapped[List["Allergies_list"]] = relationship(back_populates="health_profile_rel", secondary="mydb.Patient_health_profile_to_allergies")
    logs_rel: Mapped[List["Logs"]] = relationship(back_populates="health_profile_rel")
    contraindications_rel: Mapped[List["Contraindications_list"]] = relationship(back_populates="health_profile_rel", secondary="mydb.Contraindications_to_patient_profile")
    treatment_rel: Mapped[List["Treatments_history"]] = relationship(back_populates="health_profile_rel")
    patient_rel: Mapped["Patient"] = relationship(back_populates="health_profile_rel")


class Treatments_history(Base):
    __tablename__ = "Treatments_history"
    __table_args__ = {'schema': 'mydb'}

    id_treatment: Mapped[int] = mapped_column(Integer, primary_key=True)
    id_patient_health_profile: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Patient_health_profile.id_health_profile"))
    assignment_date: Mapped[dt.datetime] = mapped_column(DateTime)
    status_treatment: Mapped[str] = mapped_column(String(45))
    result_efficiency: Mapped[int | None] = mapped_column(Integer, nullable=True)

    selection_system_rel: Mapped[List["Medicament_selection_system"]] = relationship(back_populates="treatment_rel")
    health_profile_rel: Mapped["Patient_health_profile"] = relationship(back_populates="treatment_rel")


class Medicament_selection_system(Base):
    __tablename__ = "Medicament_selection_system"
    __table_args__ = {'schema': 'mydb'}

    id_select: Mapped[int] = mapped_column(Integer, primary_key=True)
    treatnment_history_id: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Treatments_history.id_treatment"))
    disease: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Disease_list.id_disease"))
    medicament: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Medicament_list.id_medicament"))
    med_lab_has_on_stock: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Med_lab_stock.id_num"))

    treatment_rel: Mapped["Treatments_history"] = relationship(back_populates="selection_system_rel")
    disease_define_rel: Mapped["Disease_list"] = relationship(back_populates="selection_system_rel")
    medicament_define_rel: Mapped["Medicament_list"] = relationship(back_populates="selection_system_rel")
    med_lab_rel: Mapped["Med_lab_stock"] = relationship(back_populates="selection_system_rel")


class Contraindications_list(Base):
    __tablename__ = "Contraindications_list"
    __table_args__ = {'schema': 'mydb'}

    id_contraindications: Mapped[int] = mapped_column(Integer, primary_key=True)
    name_contraindications: Mapped[str] = mapped_column(String(45))
    desc_contraindications: Mapped[str | None] = mapped_column(String(100), nullable=True)

    health_profile_rel: Mapped[List["Patient_health_profile"]] = relationship(back_populates="contraindications_rel", secondary="mydb.Contraindications_to_patient_profile")
    medicament_rel: Mapped[List["Medicament_list"]] = relationship(back_populates="contraindications_rel", secondary="mydb.Contraindications_to_medicament")


class Symptom_to_disease(Base):
    __tablename__ = "Symptom_to_disease"
    __table_args__ = {'schema': 'mydb'}

    id_sympt: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Symptom_list.id_symptom"), primary_key=True)
    id_disease: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Disease_list.id_disease"), primary_key=True)


class Contraindications_to_medicament(Base):
    __tablename__ = "Contraindications_to_medicament"
    __table_args__ = {'schema': 'mydb'}

    contraind_id: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Contraindications_list.id_contraindications"), primary_key=True)
    med_id: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Medicament_list.id_medicament"), primary_key=True)


class Logs(Base):
    __tablename__ = "Logs"
    __table_args__ = {'schema': 'mydb'}

    id_log: Mapped[int] = mapped_column(Integer, primary_key=True)
    patient_log_id: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Patient_health_profile.id_health_profile"))
    date_log: Mapped[dt.datetime] = mapped_column(TIMESTAMP)
    action_log: Mapped[str] = mapped_column(String(100))

    health_profile_rel: Mapped["Patient_health_profile"] = relationship(back_populates="logs_rel")


class Med_to_sympt(Base):
    __tablename__ = "Med_to_sympt"
    __table_args__ = {'schema': 'mydb'}

    id_med_to_sympt: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Medicament_list.id_medicament"), primary_key=True)
    id_sympt_to_med: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Symptom_list.id_symptom"), primary_key=True)
    efficiency: Mapped[int] = mapped_column(Integer)


class Medicament_interaction(Base):
    __tablename__ = "Medicament_interaction"
    __table_args__ = {'schema': 'mydb'}

    med_inter_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    medicament_id_1: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Medicament_list.id_medicament"))
    medicament_id_2: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Medicament_list.id_medicament"))
    interaction_index: Mapped[int | None] = mapped_column(Integer, nullable=True)
    interaction_description: Mapped[str | None] = mapped_column(String(100), nullable=True)

    medicament1_rel: Mapped["Medicament_list"] = relationship(back_populates="interaction1_rel",
                                                              foreign_keys=[medicament_id_1])
    medicament2_rel: Mapped["Medicament_list"] = relationship(back_populates="interaction2_rel",
                                                              foreign_keys=[medicament_id_2])


class Medicament_factory(Base):
    __tablename__ = "Medicament_factory"
    __table_args__ = {'schema': 'mydb'}

    id_med_factory: Mapped[int] = mapped_column(Integer, primary_key=True)
    medicament_id: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Medicament_list.id_medicament"))
    available_to_produce: Mapped[bool] = mapped_column(Boolean, default=True)

    medicament_rel: Mapped["Medicament_list"] = relationship(back_populates="factory_rel")


class Allergies_list(Base):
    __tablename__ = "Allergies_list"
    __table_args__ = {'schema': 'mydb'}

    id_allergies: Mapped[int] = mapped_column(Integer, primary_key=True)
    allergies_name: Mapped[str] = mapped_column(String(45))
    allergies_seriousness: Mapped[int] = mapped_column(Integer)
    allergies_description: Mapped[str | None] = mapped_column(String(100), nullable=True)

    health_profile_rel: Mapped[List["Patient_health_profile"]] = relationship(back_populates="allergies_rel", secondary="mydb.Patient_health_profile_to_allergies")
    medicament_rel: Mapped[List["Medicament_list"]] = relationship(back_populates="allergies_rel", secondary="mydb.Alergic_reaction_on_medicament")


class Patient_health_profile_to_allergies(Base):
    __tablename__ = "Patient_health_profile_to_allergies"
    __table_args__ = {'schema': 'mydb'}

    health_prof_to_alerg: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Patient_health_profile.id_health_profile"), primary_key=True)
    alergs_to_health_prof: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Allergies_list.id_allergies"), primary_key=True)


class Analysis_list(Base):
    __tablename__ = "Analysis_list"
    __table_args__ = {'schema': 'mydb'}

    id_analysis: Mapped[int] = mapped_column(Integer, primary_key=True)
    analysis_name: Mapped[str] = mapped_column(String(45))
    analysis_code: Mapped[str] = mapped_column(String(45))
    analysis_category: Mapped[str] = mapped_column(String(45))
    norma_min: Mapped[float] = mapped_column(Float)
    norma_max: Mapped[float] = mapped_column(Float)

    analysis_history_rel: Mapped[List["Med_analysis_history"]] = relationship(back_populates="analysis_rel")


class Med_analysis_history(Base):
    __tablename__ = "Med_analysis_history"
    __table_args__ = {'schema': 'mydb'}

    id_analysis: Mapped[int] = mapped_column(Integer, primary_key=True)
    patient_health_profile: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Patient_health_profile.id_health_profile"))
    analysis_type: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Analysis_list.id_analysis"))
    analysis_summary: Mapped[str] = mapped_column(String(100))
    analysis_date: Mapped[dt.date] = mapped_column(Date)
    analysis_result: Mapped[str] = mapped_column(String(100))

    analysis_rel: Mapped["Analysis_list"] = relationship(back_populates="analysis_history_rel")
    health_profile_rel: Mapped["Patient_health_profile"] = relationship(back_populates="analysis_history_rel")


class Alergic_reaction_on_medicament(Base):
    __tablename__ = "Alergic_reaction_on_medicament"
    __table_args__ = {'schema': 'mydb'}

    alergies_to_med: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Allergies_list.id_allergies"), primary_key=True)
    med_to_alergies: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Medicament_list.id_medicament"), primary_key=True)


class Health_indicator_dynamic(Base):
    __tablename__ = "Health_indicator_dynamic"
    __table_args__ = {'schema': 'mydb'}

    id_indicator: Mapped[int] = mapped_column(Integer, primary_key=True)
    patient_indicator_id: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Patient_health_profile.id_health_profile"))
    measurement_date: Mapped[dt.datetime] = mapped_column(DateTime)
    blood_presure_systolic: Mapped[int | None] = mapped_column(Integer, nullable=True)
    blood_presure_diastolic: Mapped[int | None] = mapped_column(Integer, nullable=True)
    heart_rate: Mapped[int | None] = mapped_column(Integer, nullable=True)
    bode_temperature: Mapped[float | None] = mapped_column(Float, nullable=True)
    oxygen_seturation: Mapped[int | None] = mapped_column(Integer, nullable=True)
    remark_description: Mapped[str | None] = mapped_column(String(100), nullable=True)

    health_profile_rel: Mapped["Patient_health_profile"] = relationship(back_populates="indicators_rel")


class Contraindications_to_patient_profile(Base):
    __tablename__ = "Contraindications_to_patient_profile"
    __table_args__ = {'schema': 'mydb'}

    contraindications_list_id: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Contraindications_list.id_contraindications"), primary_key=True)
    health_profile_id: Mapped[int] = mapped_column(Integer, ForeignKey("mydb.Patient_health_profile.id_health_profile"), primary_key=True)
