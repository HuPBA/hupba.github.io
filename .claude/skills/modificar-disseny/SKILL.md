---
name: modificar-disseny
description: Com canviar el disseny de la web HuPBA (colors, tipografia, components, maquetació, mode fosc, accessibilitat) sense trencar l'estil existent. Usa-la per a qualsevol edició de assets/style.css, templates/page.html o del hero.
---
# Modificar el disseny

Llegeix `DESIGN.md` (principis i decisions) i, per revisar, delega a l'agent `dissenyador-accessibilitat`.

## Identitat visual (no canviar sense decisió)
- **Modern i viu, però no una landing page**: menú **sempre visible** (cap hamburguesa), Home amb continguts reals.
- Degradat blau→cian (`--g1`, `--g2`, `--g3`), il·lustració pròpia `assets/img/motif.svg`, cares circulars de persones, línies d'accent amb degradat, tipografia sans de sistema, mode fosc automàtic.
- Descartats: plantilla clàssica serif tipus Willow; landing tipus Stanford amb targetes i menú amagat.

## On és cada cosa
- **Tokens** (`:root` a l'inici de `assets/style.css`): `--bg --fg --muted --accent --line --soft --g1 --g2 --g3`; el mode fosc els redefineix a `@media (prefers-color-scheme:dark)`. **Canvia colors editant els tokens**, mai amb valors solts a les regles.
- **Components** (classes): `.top/.bar/.brand/nav` (capçalera), `.hero` (Home), `.band` (títol de les altres pàgines), `.block` (seccions de la Home), `.lines` (línies de recerca), `.topic` (tema de Research), `.people` (llista de persones), `.faces` (cares a la Home), `.projects` (llista amb any), `details/summary`, `footer`.
- **Estructura comuna**: `templates/page.html` (skip link, capçalera, `<main>`, peu). **Hero de la Home**: `HOME_HERO` a `scripts/build_site.py`.
- **Amplada de contingut**: `.wrap` 62rem.

## Procediment
1. Edita `assets/style.css` (o plantilla/hero). Una sola fulla d'estil, sense preprocessadors.
2. Si toques HTML estructural, regenera: `python3 scripts/build_site.py`.
3. Mira el resultat en local: `python3 -m http.server 8000` des de l'arrel i obre http://localhost:8000. Comprova **escriptori, 320 px de ample, mode fosc**.
4. Revisa amb l'agent `dissenyador-accessibilitat`.
5. Registra la decisió a la taula de `DESIGN.md` (data, decisió, motiu).

## Llista d'accessibilitat (WCAG 2.2 AA) — cal passar-la sempre
- Contrast ≥ 4.5:1 (3:1 text gran) en **clar i fosc**; compte amb text blanc sobre la part clara del degradat.
- Teclat complet i focus visible; un sol `<h1>` per pàgina; jerarquia de títols sense salts; `lang="en"`.
- Fotos de persones amb `alt=""` si el nom és al costat; la resta, `alt` descriptiu.
- Respecta `prefers-color-scheme` i `prefers-reduced-motion`; text ≥ 16 px; sense scroll horitzontal des de 320 px.

## No fer
Afegir JavaScript, frameworks, fonts externes o CDN; amagar el menú; posar crides a l'acció o seccions de màrqueting; hero a pantalla completa.
