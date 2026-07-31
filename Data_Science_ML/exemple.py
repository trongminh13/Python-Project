from pathlib import Path

from pandas import read_csv

_data_dir = Path(__file__).resolve().parent
data = read_csv(_data_dir / "diabetes.csv")
count_class = data.groupby("Outcome").size()
print(count_class)