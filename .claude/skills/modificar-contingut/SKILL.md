---
name: modificar-contingut
description: Com editar els textos de la web HuPBA (Home, Research, Projects, Events) i com afegir una pàgina nova, mantenint format, estil editorial i regles. No serveix per a persones (usa gestionar-persones).
---
# Modificar el contingut

Edita **`content/<pàgina>.html`** (mai l'HTML de l'arrel, que és generat) i regenera amb `python3 scripts/build_site.py`.

## Estil editorial
- **Anglès**, to sobri i factual. Sense farciment ni meta-navegació ("Welcome to…", "See our…", "coming soon", "more to come").
- Només afirmacions verificables, amb enllaç a la font quan sigui possible (`rel="noopener"`). Enllaços amb text significatiu.
- Només el que és **públic**.

## Formats per pàgina
- **Research** (`content/research.html`): un bloc `<div class="topic">` per línia amb `<h3>`, descripció, llistes de projectes i publicacions associades.
- **Projects** (`content/projects.html`): un `<h3>` de grup (p. ex. «Current and recent») i `<ul class="projects">` amb `<li><span class="yr">2024–2025</span><span><strong>Nom</strong> — descripció</span></li>`; els projectes antics poden anar dins d'un `<details>`. **Cap data inventada**: només dates que surtin d'una font.
- **Events** (`content/events.html`): `<h3>` per esdeveniment i `<ul class="projects">` amb una `<li>` per sessió (data a `yr`, títol, article, ponent).
- **Home** (`content/home.html`): `.block` amb Research (frase + 6 línies enllaçades a les ancores de `research.html`; han de coincidir amb les de Research), Projects (3) i People (`{{faces}}` s'omple sol: no el toquis).

Mira un bloc existent i **copia'n el patró** (HTML i classes); no n'inventis de nous (vegeu `modificar-disseny` si cal un component nou).

## Afegir una pàgina
1. Crea `content/<nom>.html` amb el cos (sense `<html>`, `<head>` ni capçalera).
2. Afegeix la fila a `PAGES` de `scripts/build_site.py`: `("<nom>.html", "<Nom menú>", "<Títol h1>")`. El menú es genera sol.
3. Regenera, valida i registra la decisió a `DESIGN.md`. **Només si hi ha contingut real** (principi 3).

## Contingut que encara no existeix
Publications, News, HuPBA Seminar, Human Motion Modeling: no es creen "en blanc". Quan hi hagi dades reals (p. ex. publicacions amb DBLP/ORCID), s'afegeix la pàgina sencera i es documenta la font.
