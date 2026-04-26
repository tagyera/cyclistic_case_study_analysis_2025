import pandas as pd
from pathlib import Path


def merge_all_data(input_folder_path, output_folder_path):

    path = Path(input_folder_path)

    files = list(path.glob("cleaned_*.csv"))

    df_list = [pd.read_csv(f) for f in files]

    if not df_list:
        print("No cleaned files found!")
        return None

    combined_df = pd.concat(df_list, axis=0, ignore_index=True)

    print(f"Successfully merged {len(files)} files.")
    print(f"Total rows in combined dataset is {len(combined_df)}")

    output_file = Path(output_folder_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    combined_df.to_csv(output_file, index=False)


data_path = "../../data/intermediate/"
out_path = "../../data/final/combined_data.csv"
merge_all_data(data_path, out_path)
