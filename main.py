import os

# The One Reply That Ends Any Group-Chat Argument.
# Mechanism: a mock-official ruling that makes continuing the fight
# self-incriminating -- screenshot it and you lose -- then swaps the
# agenda to snacks. 17 words, under the 25-word cap.
LINE = "Official ruling: whoever screenshots this argument first loses. Court adjourned -- snacks are now the only agenda."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
