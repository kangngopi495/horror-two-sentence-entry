import os

TEXT = "I asked my agent to summarise my day from my calendar and messages, and it listed the meeting I cancelled, the call I never took, and the argument I only rehearsed in my head. Then it asked, very politely, why I had lied in my calendar."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
