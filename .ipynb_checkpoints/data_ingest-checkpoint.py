# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.3
#   kernelspec:
#     display_name: Python [conda env:base] *
#     language: python
#     name: conda-base-py
# ---

# %%
import os
import zipfile
from abc import ABC, abstractmethod
import pandas as pd


# %%
# data ingest process standardises the ingest process making it repeatable,
# and adaptable to different file formats while checking for specific file errors.

# %%
# Defined abstract class
class DataIngestor(ABC):
    @abstractmethod
    def ingest(self, file_path:str) -> pd.DataFrame:
        pass

# Implement Zip file ingest class
class ZipDataIngestor(DataIngestor):
    def ingest(self, file_path: str) -> pd.DataFrame:

        # ensure file extension is zip
        if not file_path.endswith('.zip'):
            raise ValueError('The file selected is not a zip file')

        # extract zip file
        with zipfile.ZipFile(file_path, 'r') as zip_ref:
            zip_ref.extractall('extracted_data')

        # Find extracted csv file
        extracted_files = os.listdir('extracted_data')
        csv_files = [f for f in extracted_files if f.endswith('.csv')]

        # Handle extracted csv file errors of no csv files or duplicates.
        if len(csv_files) == 0:
            raise FileNotFoundError('No csv files in extracted data.')
        if len(csv_files) > 1:
            raise ValueError("Multiple csv files found in directory. Specify which file to select.")

        # Read csv and return dataframe
        csv_file_path = os.path.join('extracted_data', csv_files[0])
        return pd.read_csv(csv_file_path)
        
# Implement Zip file ingest class
class CSVDataIngestor(DataIngestor):
    def ingest(self, file_path: str) -> pd.DataFrame:

        # ensure file extension is zip
        if not file_path.endswith('.csv'):
            raise ValueError('The file selected is not a csv file')

        return pd.read_csv(file_path)

# %%
# Create DataIngestor
class DataIngestFactory:
    @staticmethod
    def get_data_ingestor(file_extension: str)-> DataIngestor:
        if file_extension == '.zip':
            return ZipDataIngestor()

        # Handle file error if selected file is not a format available in the data ingest factory.
        # User ability to expand functionality to other file formats/ingest methods.
        else:
            raise ValueError(f"No ingestor available for file extension: {file_extension}")



# %%
if __name__ == "__main__":
    # File path
    file_path = input().strip()

    # determine file extension
    file_extension = os.path.splittext(file_path)[1]

    # Select correct data ingestor
    data_ingestor = DataIngestFactory.get_data_ingestor(file_extension)

    # Ingest data and load dataframe
    df = data_ingestor.ingest(file_path)

    print(df.head())
    
