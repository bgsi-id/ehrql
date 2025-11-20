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

    ckg_patients = QueryTable(
        """
        SELECT
            pasien_id AS patient_id,
            jenis_kelamin AS sex,
            tgl_lahir AS date_of_birth,
            state,
            jenis_sarana_name AS health_facility_name,
            provinsi_name AS province,
            jenis_klaster AS cluster_type,
            kelas AS school_year,
            PPM00000168 AS	'is_regulary_exercise',
            PPM00000175 AS	'has_kanker_usus',
            PPM00000288 AS	'has_smoking_history_APCS',
            PPM00000176 AS	'has_hepatitisB_test_positive',
            PPM00000177 AS	'has_hepatitisB_family_history',
            PPM00000178 AS	'has_sex_with_non_marriage_partner',
            PPM00000179 AS	'has_blood_transfusion',
            PPM00000180 AS	'has_hemodialisis',
            PPM00000181 AS	'has_used_drugs',
            PPM00000182 AS	'has_hiv',
            PPM00000221 AS	'has_received_hepatitisC_medication',
            PPM00000230 AS	'has_cholesterol_checked',
            PPM00000126 AS	'weight_loss_past_three_months',
            PPM00000128 AS	'has_difficulty_eating',
            PPM00000129 AS	'is_upper_arm_circumference_lower_21_cm AS',
            PPM00000137 AS	'has_psychological_stress',
            PPM00000139 AS	'has_depression_past_two_weeks',
            PPM00000141 AS	'has_little_interest_past_two_weeks',
            PPM00000142 AS	'is_satisfied_life_past_two_weeks',
            PPM00000149 AS	'is_usually_bored_past_two_weeks',
            PPM00000151 AS	'is_feeling_powerless',
            PPM00000153 AS	'is_feeling_worthless_now',
            PPM00000183 AS	'is_smoked_last_year',
            PPM00000185 AS	'has_ever_smoked',
            PPM00000218 AS	'has_secondhand_smoke_1mth',
            PPM00000187 AS	'has_persistent_cough_2wks',
            PPM00000188 AS	'has_household_tb_contact',
            PPM00000282 AS	'has_tb_symptomps_or_contact_history',
            PPM00000160 AS	'has_ever_dx_diabetes',
            PPM00000203 AS	'has_ever_dx_hypertension',
            PPM00000088 AS	'has_sob_fast_walking_flat_or_uphill',
            PPM00000100 AS	'has_phlegm_without_cold_flu',
            PPM00000104 AS	'has_cough_without_cold_flu',
            PPM00000107 AS	'has_spirometry_checked',
            PPM00000250 AS	'has_smoking_history'
        FROM
            ckg
        """
    )
