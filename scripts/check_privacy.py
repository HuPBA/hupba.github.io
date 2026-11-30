#!/usr/bin/env python3
"""Comprova que el repositori públic no conté dades privades. Falla (codi 1) si en troba.
Ús: python3 scripts/check_privacy.py
Mira els fitxers seguits per git: correus, patrons de secrets i rutes privades (.local/, privat/)."""
import re, subprocess, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
SECRET = re.compile(r"(?i)(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*['\"][^'\"\s]{6,}|BEGIN (RSA |OPENSSH )?PRIVATE KEY|ghp_[A-Za-z0-9]{20,}")
TEXT = {".html", ".css", ".json", ".md", ".py", ".yml", ".yaml", ".txt", ".svg", ".sh"}
ALLOW_EMAIL = {"noreply@github.com"}   # afegir aquí adreces genèriques justificades

def tracked():
    try:
        out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    except Exception:
        return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]
    return [ROOT / f for f in out.splitlines()]

errs = []
for p in tracked():
    rel = p.relative_to(ROOT).as_posix()
    if rel.startswith((".local/", "privat/")): errs.append(f"{rel}: carpeta privada seguida per git")
    if p.suffix.lower() not in TEXT or rel == "scripts/check_privacy.py": continue
    txt = p.read_text(encoding="utf-8", errors="ignore")
    for m in EMAIL.findall(txt):
        if m.lower() not in ALLOW_EMAIL: errs.append(f"{rel}: correu {m[:3]}…")
    if SECRET.search(txt): errs.append(f"{rel}: possible secret")
if errs:
    print("\n".join("ERROR " + e for e in errs)); sys.exit(1)
print("privacitat: OK")
