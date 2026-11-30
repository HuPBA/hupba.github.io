---
name: publicar-canvis
description: Flux de treball per fer canvis a la web HuPBA sense trencar res i publicar-los - branca, validacions, pull request, CI, desplegament a GitHub Pages i com desfer un canvi. Pensada perquè qualsevol col·laborador pugui editar amb seguretat.
---
# Publicar canvis

## Flux per a col·laboradors (recomanat)
1. `git switch -c <tema-curt>` (mai directament a `main`).
2. Fes el canvi amb la skill que toqui (`modificar-contingut`, `gestionar-persones`, `modificar-disseny`).
3. Valida i regenera (ha de donar **0 errors**):
```bash
python3 scripts/validate_people.py
python3 scripts/build_site.py
python3 scripts/check_privacy.py
python3 scripts/build_site.py --check
```
4. Mira-ho en local: `python3 -m http.server 8000` → http://localhost:8000.
5. Commit petit, un per tema, missatge en català.
6. Obre una **pull request** a `main`. El CI («Valida dades») ha de ser verd. Qui n'és responsable la revisa i la fusiona.
7. En fusionar, GitHub Pages publica sol (1–2 minuts): https://hupba.github.io/.

## Què no es toca sense el responsable
`DESIGN.md` (principis), `AGENTS.md` (normes), `.github/workflows`, l'esquema de `people.json`, i qualsevol decisió que contradigui el que hi ha escrit. Si un canvi ho exigeix, s'obre PR **separada** que ho expliqui.

## Desfer un canvi
`git revert <commit>` i nova PR (o directament si és urgent). Mai `push --force` a `main`.

## Per a agents
- No facis push ni modifiquis GitHub sense confirmació de la persona.
- Abans de donar la tasca per acabada, passa les 4 ordres del pas 3.
- Si l'objectiu és només proposar, deixa el diff i no publiquis.

## Configuració recomanada (la fa el propietari de l'organització)
Protecció de `main`: exigir PR i el check «Valida dades»; col·laboradors amb permís d'escriptura mitjançant un equip de l'organització. Cap secret és necessari per desplegar.
