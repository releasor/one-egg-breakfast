import os
LINE = "Whisk one egg with a spoon of leftover rice and scallion, fry thin in chili oil until the edges crisp like lace, fold over soy sauce: crispy, fluffy, done in 3 minutes."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
