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
