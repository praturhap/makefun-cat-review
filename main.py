REVIEW = "One star. I attend every video call, contributing 'jjjjjjjj.' He mutes me, then serves dinner late. Chair remains his."

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(REVIEW)
