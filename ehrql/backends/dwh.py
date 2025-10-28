import ehrql.tables.dwh
from ehrql.backends.base import QueryTable, SQLBackend
from ehrql.query_engines.trino import TrinoQueryEngine


class DWHBackend(SQLBackend):
    display_name = "DWH"
    query_engine_class = TrinoQueryEngine
    patient_join_column = "patient_id"
    implements = [ehrql.tables.dwh]

    patients = QueryTable(
        """
        SELECT
            id_subject AS patient_id,
            sex,
            hospital_name,
            participant_type,
            province,
            age_at_recruitment,
            creation_date
        FROM
            staging_demography
        WHERE
            participant_type IN ('KONTROL', 'PASIEN', 'POPULASI UMUM')
        ORDER BY
            creation_date DESC
        """
    )
