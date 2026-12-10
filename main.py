import os

LINE = 'Session expired while you typed "Sorry for the late reply." Please log in and be later.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)

print(LINE)
print(f"{len(LINE)} characters")
