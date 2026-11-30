# Com col·laborar a la web de HuPBA

Web estàtica pública (https://hupba.github.io/). **Tot el que és al repositori és públic.**

## Per començar (5 minuts)
1. Clona el repositori. Només cal **Python 3** (sense dependències).
2. Llegeix `.claude/skills/guia-web/SKILL.md`: mapa de la web, què s'edita i què es genera.
3. Tria la guia de la teva tasca (són fitxers de text normal, es llegeixen igual sense Claude):

| Tasca | Guia |
|---|---|
| Disseny, colors, components | `.claude/skills/modificar-disseny/SKILL.md` |
| Textos de Research / Projects / Events | `.claude/skills/modificar-contingut/SKILL.md` |
| Persones i fotos | `.claude/skills/gestionar-persones/SKILL.md` |
| Validar, PR i publicar | `.claude/skills/publicar-canvis/SKILL.md` |
| Dades privades (fora del repo) | `.claude/skills/dades-privades/SKILL.md` |

## Les quatre regles
1. No s'editen els HTML de l'arrel: es generen (`python3 scripts/build_site.py`).
2. Cap dada privada (correus, credencials, notes internes).
3. Cada afirmació sobre una persona porta font pública.
4. Abans de pujar: `validate_people.py`, `build_site.py`, `check_privacy.py` i `build_site.py --check`, tots sense errors.

Els canvis van per **pull request**; el CI valida i una persona responsable fusiona. Normes completes: `AGENTS.md`; decisions de disseny: `DESIGN.md`.
