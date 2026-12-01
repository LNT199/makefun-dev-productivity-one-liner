LINE = "My pull request had 400 lines. Review took two weeks. The only comment was 'nit: typo.'"
print(LINE)
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)




