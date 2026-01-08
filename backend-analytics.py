import pandas as pd
from backend.database import engine

def rentabilite_client():
    df = pd.read_sql("production", engine)
    result = df.groupby("client_id").agg({
        "tonnage": "sum",
        "cout": "sum"
    })
    result["cout_par_tonne"] = result["cout"] / result["tonnage"]
    return result

def conso_machine():
    df = pd.read_sql("production", engine)
    return df.groupby("machine_id")["carburant"].sum()
