# Voice: a house cat's one-star review of its owner's work-from-home setup.
REVIEW = "One star. I attend every video call, contributing 'jjjjjjjj.' He mutes me, then serves dinner late. Chair remains his."
assert 0 < len(REVIEW) <= 130, "review must be 1-130 characters"

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(REVIEW)
