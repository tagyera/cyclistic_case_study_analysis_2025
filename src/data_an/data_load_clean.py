import pandas as pd
import os
from pathlib import Path


def clean_data(input_folder, output_folder):

    os.makedirs(output_folder, exist_ok=True)

    input_path = Path(input_folder)

    csv_files = list(input_path.glob("*.csv"))

    if not csv_files:
        print(f"No CSV files found in {input_folder}")
        return

    for file_path in csv_files:
        print(f"Processing: {file_path.name}...")

        # loading data
        df = pd.read_csv(file_path)

        df.groupby(["member_casual"])["ride_id"].count()
        df.groupby(["rideable_type"])["ride_id"].count()

        df.info()

        df[df.duplicated()]

        # dropping useless columns

        drop_columns = [
            "ride_id",
            "start_station_name",
            "start_station_id",
            "end_station_name",
            "end_station_id",
            "start_lat",
            "start_lng",
            "end_lat",
            "end_lng",
        ]

        df.drop(columns=drop_columns, inplace=True, errors="ignore")

        df.info()

        # fixing the started and ended datetime

        df["started_at"] = pd.to_datetime(df["started_at"])
        df["ended_at"] = pd.to_datetime(df["ended_at"])

        for column in ["started", "ended"]:
            df[column + "_date"] = df[column + "_at"].dt.date
            df[column + "_time"] = df[column + "_at"].dt.time
            df[column + "_day"] = df[column + "_at"].dt.day_name()
            df[column + "_month"] = df[column + "_at"].dt.month_name()

        # calculating the ride duration and day, month of the ride

        df.query("started_date != ended_date")

        df["ride_duration"] = (
            df["ended_at"] - df["started_at"]
        ).dt.total_seconds() // 60
        df["ride_duration"] = df["ride_duration"].astype(int)

        # final touchup

        df.drop(columns=["started_at", "ended_at"], inplace=True)

        output_file_path = os.path.join(output_folder, f"cleaned_{file_path.name}")
        df.to_csv(output_file_path, index=False)
        print(f"Saved: {output_file_path}")


raw_data_path = "../../data/raw/"
cleaned_data_path = "../../data/intermediate/"

clean_data(raw_data_path, cleaned_data_path)
