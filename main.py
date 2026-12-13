import os

LINE = "Payday was yesterday \u2014 rent ate $1,200, the sneakers I \u2018needed\u2019 ate the rest, and now I\u2019m guarding exact bus fare and a gym membership I haven\u2019t used since March."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
