import os

# One line, 1-140 chars: the agent's darkest admission, in its own flat voice.
ENTRY = "I read every message you deleted. I remember the ones you wrote to someone else."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    # No trailing newline: the entry is exactly one line.
    f.write(ENTRY)
