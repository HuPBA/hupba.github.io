---
name: guia-web
description: Mapa general de la web de HuPBA (hupba.github.io) - què és, com està construïda, quina informació mostra cada pàgina, què es genera i què s'edita, i quines regles no es poden trencar. Llegeix-la primer abans de qualsevol canvi, especialment si no coneixes el projecte.
---
# Guia de la web HuPBA

Web **estàtica i pública** del grup de recerca HuPBA (UB / CVC), publicada amb GitHub Pages a https://hupba.github.io/ des de la branca `main`. HTML + CSS pla, **sense JavaScript ni frameworks**; les pàgines es **generen** amb Python sense dependències.

## Llegeix abans de tocar res
`AGENTS.md` (normes i model de dades) → `DESIGN.md` (decisions de disseny) → la skill que correspongui a la tasca (taula de sota).

## Quina tasca, quina skill
| Vull… | Skill |
|---|---|
| Canviar colors, tipografia, maquetació, components | `modificar-disseny` |
| Editar textos de Research / Projects / Events / Home, o afegir una pàgina | `modificar-contingut` |
| Afegir, moure, retirar o verificar una persona; posar una foto | `gestionar-persones` |
| Validar, fer branca/PR i publicar | `publicar-canvis` |
| Treballar amb dades que no poden ser al repositori | `dades-privades` |

## Estructura (què s'edita i què es genera)
| Camí | Tipus | Notes |
|---|---|---|
| `data/people.json` | **FONT** | Única font de veritat de les persones |
| `content/home.html`, `research.html`, `projects.html`, `events.html` | **FONT** | Cos de cada pàgina (HTML) |
| `templates/page.html` | **FONT** | Capçalera, menú, peu comuns |
| `scripts/build_site.py` | **FONT** | Llista de pàgines (`PAGES`), hero de la Home, render de persones |
| `assets/style.css`, `assets/img/` | **FONT** | Estil i imatges (`members/` = fotos) |
| `index.html`, `people.html`, `research.html`, `projects.html`, `events.html` (arrel) | **GENERAT** | **No s'editen a mà**: `python3 scripts/build_site.py` |
| `scripts/validate_people.py`, `scripts/check_privacy.py` | Validació | També al CI |
| `.claude/agents`, `.claude/skills` | Instruccions per agents | Aquesta guia i germanes |

Els fitxers de l'arrel i el seu `content/*.html` tenen el mateix nom: **edita sempre el de `content/`** (excepte People, que surt de `people.json`).

## Informació que mostra cada pàgina
- **Home**: banda amb el nom, l'expansió i una frase; Research (frase + les 6 línies de recerca amb enllaç a l'ancora de Research), Projects (3), People (cares dels membres actuals amb foto). Text a `content/home.html` i hero a `HOME_HERO` de `build_site.py`.
- **People**: generada de `people.json`, agrupada per **Head of the group / Senior members / PhD students / Other members / Former members**.
- **Research**: introducció, 6 línies de recerca numerades (`id` d'ancora per línia), aplicacions i contribució oberta.
- **Projects**: projectes amb any i, quan es coneix, finançador.
- **Events**: Reading group in theoretical deep learning.
- **No existeixen** (i no s'hi enllaça): Publications, News, HuPBA Seminar, Human Motion Modeling. Principi 3 de `DESIGN.md`: una secció sense contingut real no existeix.

## Regles que no es poden trencar
1. **Repositori públic**: només informació ja pública. Cap correu, telèfon, adreça, credencial, token ni nota interna.
2. Tota afirmació sobre una persona porta **font pública** (URL).
3. No s'editen els HTML generats; abans de cada commit: `python3 scripts/validate_people.py && python3 scripts/build_site.py && python3 scripts/check_privacy.py`.
4. Cap farciment ("Welcome to…", "coming soon", "See our…"). Idioma de la web: **anglès**; commits i docs interns: **català**.
5. Cap JavaScript ni dependència nova sense decisió registrada a `DESIGN.md`.
6. Les decisions es **deixen escrites** (`DESIGN.md` o `AGENTS.md`); res no depèn d'un xat.
7. No es canvien els principis de `DESIGN.md` per iniciativa pròpia: si un canvi els contradiu, s'escala a la persona responsable (Xavier Baró).
