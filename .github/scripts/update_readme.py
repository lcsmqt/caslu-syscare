"""Reescreve o bloco entre os marcadores do README com os últimos commits."""
import re
import subprocess

START, END = "<!-- UPDATES:START -->", "<!-- UPDATES:END -->"
log = subprocess.run(
    ["git", "log", "-n", "30", "--no-merges", "--date=short", "--pretty=%ad\x1f%s"],
    capture_output=True, text=True, encoding="utf-8", check=True).stdout.splitlines()
rows = []
for line in log:
    date, _, subject = line.partition("\x1f")
    if subject.startswith("docs(readme)"):
        continue
    subject = subject.replace("<", "&lt;").replace("|", r"\|")
    rows.append(f"- `{date}` — {subject}")
block = START + "\n" + "\n".join(rows[:10]) + "\n" + END

with open("README.md", encoding="utf-8") as f:
    text = f.read()
if START not in text or END not in text:
    raise SystemExit("README sem marcadores; nada a fazer")
new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
if new != text:
    with open("README.md", "w", encoding="utf-8", newline="\n") as f:
        f.write(new)
