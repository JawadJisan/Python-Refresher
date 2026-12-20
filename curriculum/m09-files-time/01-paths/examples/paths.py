from pathlib import Path

here = Path.cwd()
config = here / "project" / "config" / "settings.json"
print(config.name, config.stem, config.suffix, config.parent.name)

(here / "project" / "data").mkdir(parents=True, exist_ok=True)       # like mkdir -p
for name in ["jan.csv", "feb.csv", "notes.txt"]:
    (here / "project" / "data" / name).write_text("x\n", encoding="utf-8")

data = here / "project" / "data"
print(sorted(p.name for p in data.iterdir()))
print(sorted(p.name for p in data.glob("*.csv")))
print([p.relative_to(here).as_posix() for p in sorted(here.joinpath("project").rglob("*.txt"))])

print(config.exists(), (data / "jan.csv").exists(), config.with_suffix(".toml").name)

for p in data.iterdir():                  # tidy up
    p.unlink()
data.rmdir()
(here / "project").rmdir()
