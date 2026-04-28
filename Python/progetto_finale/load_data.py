import pandas as pd
import os

BASE_DIR = os.path.join(os.path.dirname(__file__), "data_set")

def load_amazon_sale():
    return pd.read_csv(os.path.join(BASE_DIR, "Amazon Sale Report.csv"))

def load_sale_report():
    return pd.read_csv(os.path.join(BASE_DIR, "Sale Report.csv"))

def load_international_sale():
    return pd.read_csv(os.path.join(BASE_DIR, "International sale Report.csv"))

def load_expense():
    return pd.read_csv(os.path.join(BASE_DIR, "Expense IIGF.csv"))

def load_may_2022():
    return pd.read_csv(os.path.join(BASE_DIR, "May-2022.csv"))

def load_pl_march():
    return pd.read_csv(os.path.join(BASE_DIR, "P  L March 2021.csv"))

def load_cloud_warehouse():
    return pd.read_csv(os.path.join(BASE_DIR, "Cloud Warehouse Compersion Chart.csv"))
