import os
import pandas as pd
from typing import Optional

class DataRepository:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def load_trajectory_data(self) -> Optional[pd.DataFrame]:
        target_path = os.path.abspath(self.file_path)
        if not os.path.exists(target_path):
            return None
        
        try:
            dataset = pd.read_csv(target_path)
            if not {'velocity_x', 'velocity_y'}.issubset(dataset.columns):
                raise ValueError("Dataset is missing necessary velocity features.")
            return dataset.reset_index(drop=True)
        except Exception as err:
            print(f"[ERROR] Failed to ingest data: {str(err)}")
            return None
