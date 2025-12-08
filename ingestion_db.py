
import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time


def ingest_db(df, table_name, engine):
    """
    Inserts a pandas DataFrame into the database
    under the given table name.
    """
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)


def load_raw_data():
    """
    Reads all CSV files from the data folder (or current directory)
    and inserts them into a SQLite database (inventory.db).
    Logs the entire process.
    """
    start_time = time.time()

    # Create logs folder if not present
    if not os.path.exists("logs"):
        os.makedirs("logs")

    # Set up logging
    logging.basicConfig(
        filename="logs/ingestion_db.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filemode="a"
    )

    # Detect data folder or use current directory
    data_folder = "data" if os.path.exists("data") else "."

    # Create SQLite database connection
    engine = create_engine("sqlite:///inventory.db")

    # Loop through all CSV files
    for file in os.listdir(data_folder):
        if file.endswith(".csv"):
            try:
                file_path = os.path.join(data_folder, file)
                df = pd.read_csv(file_path)
                table_name = file[:-4]  # remove '.csv'

                logging.info(f"Ingesting {file} into database as {table_name}")
                ingest_db(df, table_name, engine)
                logging.info(f"Inserted {file} successfully with {df.shape[0]} rows and {df.shape[1]} columns.")

            except Exception as e:
                logging.error(f"Error while processing {file}: {e}")

    # Log total time taken
    end_time = time.time()
    total_time = (end_time - start_time) / 60
    logging.info(f"Ingestion completed in {total_time:.2f} minutes.")
    print(f"All CSV files ingested successfully in {total_time:.2f} minutes.")


if __name__ == "__main__":
    load_raw_data()
