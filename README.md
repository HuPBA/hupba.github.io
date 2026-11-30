# HuPBA

Web del grup de recerca HuPBA (Human Pose Recovery and Behavior Analysis), Universitat de Barcelona.

**Web publicada**: https://hupba.github.io/ (GitHub Pages, branca `main`).

HTML i CSS pla, sense JavaScript ni frameworks. Les pàgines es **generen** amb Python 3 sense dependències a partir de `content/`, `templates/` i `data/people.json`.

## Treballar-hi
- **Persones**: `data/people.json` (única font de veritat).
- **Textos**: `content/*.html`. **Disseny**: `assets/style.css` i `templates/page.html`.
- **No s'editen** els HTML de l'arrel: es regeneren amb `python3 scripts/build_site.py`.
- Abans de pujar:
```bash
python3 scripts/validate_people.py
python3 scripts/build_site.py
python3 scripts/check_privacy.py
python3 scripts/build_site.py --check
```
- Els canvis van per pull request; el CI («Valida dades») ho torna a comprovar.

Guia completa per a persones: [CONTRIBUTING.md](CONTRIBUTING.md).

## Treballar amb agents d'IA
El repositori porta les instruccions perquè qualsevol agent treballi igual i sense alterar el disseny, l'estructura ni les dades:

| Fitxer | Què fa |
|---|---|
| `AGENTS.md` | **Font de veritat** de les normes (secció «Abans de començar»: què llegir i en quin ordre) |
| `CLAUDE.md` | Claude Code: importa `AGENTS.md` i hi afegeix detalls propis |
| `GEMINI.md`, `.github/copilot-instructions.md` | Apuntadors a `AGENTS.md` per a Gemini i Copilot |
| `DESIGN.md` | Principis i decisions de disseny |
| `.claude/skills/` | Guies per tasca: `guia-web`, `modificar-disseny`, `modificar-contingut`, `gestionar-persones`, `publicar-canvis`, `dades-privades` |
| `.claude/agents/` | Rols especialitzats: `investigador` i `dissenyador-accessibilitat` |

### Limits i coses a tenir en compte
- **Només Claude carrega automàticament** les skills i els agents de `.claude/`. Altres eines (Codex, Cursor, Gemini, Copilot) llegeixen `AGENTS.md` o el seu apuntador, que remet a les guies, però **no n'hi ha garantia que les segueixin tan bé**: si no les carrega sol, demana-li que obri `.claude/skills/<nom>/SKILL.md`. Són Markdown normal i valen també com a instruccions de rol.
- **Només s'ha provat amb Claude Code.** El funcionament amb les altres eines no s'ha verificat.
- Els agents **proposen, no decideixen**: les dades de persones noves s'han de revisar per una persona abans d'aplicar-se, i les contradiccions entre fonts s'escalen (no es trien en silenci).
- **Cap agent hauria de pujar canvis sense confirmació humana.** Els canvis van per pull request i els fusiona una persona responsable.
- **Els principis de `DESIGN.md` i les normes d'`AGENTS.md` no es canvien per iniciativa d'un agent.** Un canvi que els contradigui exigeix una decisió explícita del responsable, registrada per escrit.
- **Repositori públic**: només hi ha el que ja es mostra a la web. Les dades privades (fonts en brut amb correus, còpies de seguretat, credencials, notes) es mantenen **fora del repo** (vegeu la skill `dades-privades`). `scripts/check_privacy.py` detecta correus, secrets i carpetes privades, però **no substitueix el judici**: revisa què s'hi puja.
- **Les fotos i dades de persones** només es publiquen si ja són públiques; davant del dubte, es pregunta.
- Els agents poden equivocar-se en el HTML i el CSS: **comprova el resultat en local** (`python3 -m http.server 8000`) en escriptori, 320 px i mode fosc.
- Si es modifica l'estructura (pàgines, fitxers, scripts), **actualitza `AGENTS.md` i la skill `guia-web`** en el mateix commit, perquè les guies no es quedin desfasades.

## Estat de les dades
Les fitxes de `people.json` es verifiquen progressivament (camp `verified`). Seccions encara no creades per falta de contingut real: Publications, News, Seminar. Detalls a `DESIGN.md`.
