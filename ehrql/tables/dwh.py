"""
This schema defines the core tables and columns which should be available in any backend
providing primary care data, allowing dataset definitions written using this schema to
run across multiple backends.
"""

import datetime

# from ehrql.codes import DMDCode, ICD10Code, SNOMEDCTCode
from ehrql.tables import Constraint, PatientFrame, Series, table


__all__ = ["patients"]


@table
class patients(PatientFrame):
    """
    Patients in primary care.

    ### Representativeness

    You can find out more about the representativeness of these data in the
    OpenSAFELY-TPP backend in:

    > The OpenSAFELY Collaborative, Colm D. Andrews, Anna Schultze, Helen J. Curtis, William J. Hulme, John Tazare, Stephen J. W. Evans, _et al._ 2022.
    > "OpenSAFELY: Representativeness of Electronic Health Record Platform OpenSAFELY-TPP Data Compared to the Population of England."
    > Wellcome Open Res 2022, 7:191.
    > <https://doi.org/10.12688/wellcomeopenres.18010.1>
    """

    sex = Series(
        str,
        description="Patient's sex.",
        implementation_notes_to_add_to_description=(
            'Specify how this has been determined, e.g. "sex at birth", or "current sex".'
        ),
        constraints=[
            Constraint.Categorical(["FEMALE", "MALE"]),  # type: ignore
            Constraint.NotNull(),
        ],
    )
    hospital_name = Series(
        str,
        description="Patient's hub origin",
        implementation_notes_to_add_to_description=(
            "Name of the hub based on the first submitter of the data (regardles of multiple ECs)"
        ),
        constraints=[
            Constraint.NotNull(),
            Constraint.Categorical(
                [
                    "BGSi Central",
                    "PKIAN RSAB Harapan Kita",
                    "RS Dr. Cipto Mangunkusumo",
                    "RS Jiwa dr. H. Marzoeki Mahdi",
                    "RS Kanker Dharmais",
                    "RS PON Prof. Dr. dr. Mahar Mardjono",
                    "RSPI Prof. Dr. Sulianti Saroso",
                    "RSPJD Harapan Kita",
                    "RSUP Dr. Sardjito",
                    "RSUP Persahabatan",
                    "RSUP Prof. Dr. IGNG Ngoerah Denpasar",
                ]
            ),  # type: ignore
        ],
    )
    participant_type = Series(
        str,
        description="Type of participant: CASE/CONTROL/GENERAL POPULATION or mixed of them",
        constraints=[
            Constraint.NotNull(),
            Constraint.Categorical(["KONTROL", "PASIEN", "POPULASI UMUM"]),  # type: ignore
        ],
    )
    province = Series(str, description="Patient's province origin based on National ID")
    age_at_recruitment = Series(
        int,
        description="Patient's age at recruitment date",
        constraints=[
            Constraint.ClosedRange(minimum=0, maximum=120)  # type: ignore
        ],
    )
    creation_date = Series(
        datetime.date,
        description="Date when the patient record was created in the database",
    )


@table
class ckg_patients(PatientFrame):
    """
    Patients in CKG

    ### Representativeness

    You can find out more about the representativeness of these data in the
    OpenSAFELY-TPP backend in:

    > The OpenSAFELY Collaborative, Colm D. Andrews, Anna Schultze, Helen J. Curtis, William J. Hulme, John Tazare, Stephen J. W. Evans, _et al._ 2022.
    > "OpenSAFELY: Representativeness of Electronic Health Record Platform OpenSAFELY-TPP Data Compared to the Population of England."
    > Wellcome Open Res 2022, 7:191.
    > <https://doi.org/10.12688/wellcomeopenres.18010.1>
    """

    sex = Series(
        str,
        description="Patient's sex.",
        implementation_notes_to_add_to_description=(
            'Specify how this has been determined, e.g. "sex at birth", or "current sex".'
        ),
        constraints=[
            Constraint.Categorical(["Laki-laki", "Perempuan"]),  # type: ignore
            Constraint.NotNull(),
        ],
    )
    date_of_birth = Series(
        datetime.date,
        description="Patients' date of birth",
    )
    state = Series(
        str,
        description="Patient's state within CKG.",
        implementation_notes_to_add_to_description=(
            "This can be dynamic due to the state of the application."
        ),
        constraints=[
            Constraint.Categorical(["daftar", "hadir", "pelayanan", "selesai"]),  # type: ignore
            Constraint.NotNull(),
        ],
    )
    health_facility_name = Series(
        str,
        description="Facility within the data taken during CKG",
        constraints=[
            Constraint.Categorical(["Pusat Kesehatan Masyarakat"]),  # type: ignore
        ],
    )
    province = Series(
        str,
        description="Patient's province basd on National ID",
        constraints=[
            Constraint.Categorical(
                [
                    "Aceh",
                    "Bali",
                    "Banten",
                    "Bengkulu",
                    "Daerah Istimewa Yogyakarta",
                    "DKI Jakarta",
                    "Gorontalo",
                    "Jambi",
                    "Jawa Barat",
                    "Jawa Tengah",
                    "Jawa Timur",
                    "Kalimantan Barat",
                    "Kalimantan Selatan",
                    "Kalimantan Tengah",
                    "Kalimantan Timur",
                    "Kalimantan Utara",
                    "Kepulauan Bangka Belitung",
                    "Kepulauan Riau",
                    "Lampung",
                    "Maluku",
                    "Maluku Utara",
                    "Nusa Tenggara Barat",
                    "Nusa Tenggara Timur",
                    "Papua",
                    "Papua Barat",
                    "Papua Barat Daya",
                    "Papua Pegunungan",
                    "Papua Selatan",
                    "Papua Tengah",
                    "Riau",
                    "Sulawesi Barat",
                    "Sulawesi Selatan",
                    "Sulawesi Tengah",
                    "Sulawesi Tenggara",
                    "Sulawesi Utara",
                    "Sumatera Barat",
                    "Sumatera Selatan",
                    "Sumatera Utara",
                ]
            ),  # type: ignore
            Constraint.NotNull(),
        ],
    )
    cluster_type = Series(
        str,
        description="Patient's origin cluster (Sekolah/Umur)",
        constraints=[
            Constraint.NotNull(),
            Constraint.Categorical(["Sekolah", "Umur"]),  # type: ignore
        ],
    )
    school_year = Series(
        str,
        description="School Year if the cluster is 'sekolah'",
        constraints=[
            Constraint.ClosedRange(1, 12)  # type: ignore
        ],
    )
    is_regulary_exercise = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_kanker_usus = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_smoking_history_APCS = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_hepatitisB_test_positive = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_hepatitisB_family_history = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_sex_with_non_marriage_partner = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_blood_transfusion = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_hemodialisis = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_used_drugs = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_hiv = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_received_hepatitisC_medication = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_cholesterol_checked = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    weight_loss_past_three_months = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_difficulty_eating = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    is_upper_arm_circumference_lower_21_cm = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_psychological_stress = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_depression_past_two_weeks = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_little_interest_past_two_weeks = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    is_satisfied_life_past_two_weeks = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    is_usually_bored_past_two_weeks = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    is_feeling_powerless = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    is_feeling_worthless_now = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    is_smoked_last_year = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_ever_smoked = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_secondhand_smoke_1mth = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_persistent_cough_2wks = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_household_tb_contact = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_tb_symptomps_or_contact_history = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_ever_dx_diabetes = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_ever_dx_hypertension = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_sob_fast_walking_flat_or_uphill = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_phlegm_without_cold_flu = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_cough_without_cold_flu = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_spirometry_checked = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
    has_smoking_history = Series(
        str,
        constraints=[
            Constraint.ClosedRange(0, 1)  # type: ignore
        ],
    )
