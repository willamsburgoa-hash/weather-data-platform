from src.database.connection import DatabaseConnection
from src.utils.logger import get_logger

logger = get_logger()


def run():

    logger.info("=" * 60)
    logger.info("AIRFLOW TASK - DATA QUALITY")
    logger.info("=" * 60)

    connection = DatabaseConnection()
    conn = connection.connect_to_database()

    cursor = conn.cursor()

    # ---------------------------------------------------------
    # 1. Total rows
    # ---------------------------------------------------------

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM weather_data;
        """
    )

    total_rows = cursor.fetchone()[0]

    logger.info(f"Total rows: {total_rows}")

    if total_rows == 0:
        raise ValueError("Data quality failed: table is empty.")

    # ---------------------------------------------------------
    # 2. NULL values
    # ---------------------------------------------------------

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM weather_data
        WHERE city IS NULL
           OR timestamp IS NULL
           OR temperature IS NULL
           OR latitude IS NULL
           OR longitude IS NULL;
        """
    )

    null_rows = cursor.fetchone()[0]

    logger.info(f"Rows with NULL critical values: {null_rows}")

    if null_rows > 0:
        raise ValueError(
            f"Data quality failed: {null_rows} rows contain NULL values."
        )

    # ---------------------------------------------------------
    # 3. Duplicates
    # ---------------------------------------------------------

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM (
            SELECT city, timestamp
            FROM weather_data
            GROUP BY city, timestamp
            HAVING COUNT(*) > 1
        ) duplicates;
        """
    )

    duplicate_groups = cursor.fetchone()[0]

    logger.info(f"Duplicate groups: {duplicate_groups}")

    if duplicate_groups > 0:
        raise ValueError(
            f"Data quality failed: {duplicate_groups} duplicate groups found."
        )

    # ---------------------------------------------------------
    # 4. Temperatures out of range
    # ---------------------------------------------------------

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM weather_data
        WHERE temperature < -50
           OR temperature > 60;
        """
    )

    invalid_temperatures = cursor.fetchone()[0]

    logger.info(
        f"Invalid temperature rows: {invalid_temperatures}"
    )

    if invalid_temperatures > 0:
        raise ValueError(
            "Data quality failed: invalid temperature values found."
        )

    # ---------------------------------------------------------
    # 5. Final check
    # ---------------------------------------------------------

    cursor.close()
    conn.close()

    logger.success("DATA QUALITY CHECK PASSED.")
    logger.success("=" * 60)