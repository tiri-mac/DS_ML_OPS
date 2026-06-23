from abc import ABC, abstractmethod
import pandas as pd
from .pipline_step import PipelineStep


class DataExplorationStep(PipelineStep):

    @abstractmethod
    def report(self, df: pd.DataFrame) -> None:
        pass

    def reun(self, df: pd.DataFrame) -> pd.DataFrame:
        self.report(df)
        return df