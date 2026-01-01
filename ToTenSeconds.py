
# Millisecond Consolidated Trades data of NVDA
# 2025-10-01 -- 2025-12-01
# https://wrds-www.wharton.upenn.edu/pages/get-data/nyse-trade-and-quote/millisecond-trade-and-quote-daily-product-2003-present-updated-daily/consolidated-trades

import pandas as pd

df = pd.read_csv("wyirxo3spjfuvotf.csv")

df['DateTime'] = pd.to_datetime(df['DATE'].str.cat(df['TIME_M'],sep=" "))
df = df.set_index("DateTime")

df_second = df.resample('10S').agg({
    'PRICE': ['first', 'max', 'min', 'last'],
    'SIZE': 'sum'
})

df_second.columns = ['Open', 'High', 'Low', 'Close', 'Volume']

# remove rows outside of the market hour
df_second = df_second.between_time('09:30', '16:00')

# only keep rows with volume larger than 0 (trade occurred)
df_second = df_second[df_second['Volume'] > 0]

# to csv
df_second.to_csv("TenSecond.csv")
