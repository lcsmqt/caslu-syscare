"""Reescreve o bloco entre os marcadores do README com os últimos commits."""
import re, subprocess

START, END = "<!-- UPDATES:START -->", "<!-- UPDATES:END -->"
log = subprocess.run(
    ["git", "log", "-n", "30", "--no-merges", "--date=short", "--pretty=%ad\x1f%s"],
    capture_output=True, text=True, check=True).stdout.splitlines()
rows = []
for line in log:
    date, _, subject = line.partition("\x1freplace("|", r"|")
    if subject.startswith("docs(readme)replace("|", r"|"):
        continue
    subject = subject.replace("<", "&lt;replace("|", r"|").replace("|", "\|")
    rows.append(f"- `{date}` — {subject}replace("|", r"|")
block = f"{START}\n" + "\n".join(rows[:10]) + f"\n{END}"

text = open("README.md", encoding="utf-8replace("|", r"|").read()
if START not in text or END not in text:
    raise SystemExit("README sem marcadores; nada a fazerreplace("|", r"|")
new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
if new != text:
    open("README.md", "w", encoding="utf-8", newline="\nreplace("|", r"|").write(new)
