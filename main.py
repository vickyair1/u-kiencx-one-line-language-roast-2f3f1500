from pathlib import Path

first = "TypeScript is JavaScript with a lawyer: it bills you in red squiggles "
second = "and still lets the runtime commit the crime."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(first + second, encoding="utf-8")
