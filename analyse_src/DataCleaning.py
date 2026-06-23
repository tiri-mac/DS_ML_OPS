from abc import abstractmethod
from .pipeline_step import PipelineStep
import pandas as pd

class DataCleaning(PipelineStep):
    
    @abstractmethod

    def clean(self, df: pd.DataFrame) -> pd.DataFrame:
        pass

    def run(self, df: pd.DataFrame) -> pd.DataFrame:
        return self.clean(df)
