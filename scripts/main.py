import requests
import pandas as pd
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import os

BASE_URL = "https://api.frankfurter.dev/v1"
start_date = (datetime.today() - timedelta(days=365)).strftime('%Y-%m-%d')
end_date = datetime.today().strftime('%Y-%m-%d')
output_folder = 'data'


def fetch_currency_data(base='EUR', target='INR'):
    url = f"{BASE_URL}/{start_date}..{end_date}"
    response = requests.get(url)
    data = response.json()
    rates = data['rates']

    df = pd.DataFrame.from_dict(rates, orient='index')
    df.index = pd.to_datetime(df.index)
    df.reset_index(inplace=True)
    df.rename(columns={'index': 'date'}, inplace=True)
    df['base'] = base
    output_path = os.path.join('..', output_folder, 'sample.csv')
    df.to_csv(output_path, index=False)
    print(f'CSV file created at : {output_path}')


fetch_currency_data()



