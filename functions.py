import pandas as pd
import os


def load_rankings():
    data_files = os.listdir('rankings')
    rankings = {}
    for file in data_files:
        if file.endswith('.csv'):
            year = file.split('.')[0]
            df = pd.read_csv(os.path.join('rankings', file), nrows = 200)
            rankings[year] = df
        elif file.endswith('.xlsx'):
            year = file.split('.')[0]
            df = pd.read_excel(os.path.join('rankings', file), sheet_name = "All", engine = 'openpyxl')
            rankings[year] = df
        elif file.endswith('xls'):
            year = file.split('.')[0]
            df = pd.read_excel(os.path.join('rankings', file), engine = 'xlrd')
            rankings[year] = df
    return rankings