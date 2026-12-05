"""Graphing unemployment rates in Ohio. By Zach Stull. The name is the purpose of the program.
Starter code was used from the textbook. 12/5/26"""

from pathlib import Path
import csv
from datetime import datetime

import matplotlib.pyplot as plt

path = Path('OHUR.csv')
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_row = next(reader)

# Extract dates and unemployment rates.
dates, rates = [], []
for row in reader:
    current_date = datetime.strptime(row[0], '%Y-%m-%d')
    rate = float(row[1])
    dates.append(current_date)
    rates.append(rate)

# Plot the rates.
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, rates, color='blue')

# Format plot.
ax.set_title("Ohio Unemployment (by Month): 1976 - 2022", fontsize=24)
ax.set_xlabel('Date', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Unemployment Rate", fontsize=16)
ax.tick_params(labelsize=16)

plt.show()