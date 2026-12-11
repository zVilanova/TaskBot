from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
EXCEL_PATH = BASE_DIR / "data" / "TaskBot_tarefas_teste.xlsx"


def read_tasks():
    df = pd.read_excel(EXCEL_PATH)
    return df
