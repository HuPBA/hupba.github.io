---
name: gestionar-persones
description: Com afegir, moure de categoria, retirar o verificar persones a la web HuPBA editant data/people.json, i com posar-ne la foto. Inclou rols, estats, fonts obligatòries i receptes. Usa-la per a qualsevol canvi de membres.
---
# Gestionar persones

**Única font de veritat: `data/people.json`** (la pàgina People i les cares de la Home se'n generen). Normes de recollida i verificació: `AGENTS.md` (secció Persones). Per investigar dades noves, delega a l'agent `investigador`.

## Camps d'una persona
`id` (slug únic en minúscules, p. ex. `maria-lopez`), `name`, `aliases` (variants del nom), `status` (`current`/`former`), `roles[]` (`role`, `from`, `to`, **`source`** = URL pública obligatòria), `website`, `links` (`scholar dblp orcid github linkedin semanticscholar openalex cvc`), `photo` (nom de fitxer a `assets/img/members/`), `affiliation`, `notes`, `verified` (AAAA-MM-DD o `null`).
Rols: `director`, `senior-member`, `postdoc`, `phd-student`, `master-student`, `research-assistant`, `visiting`, `collaborator`. El rol actual és l'**últim** de `roles`. Si `status` és `current`, l'últim rol **no té `to`**.

## On apareix cada persona (automàtic)
`former` → *Former members*; `current` + `director` → *Head of the group*; `senior-member`/`postdoc` → *Senior members*; `phd-student` → *PhD students*; la resta → *Other members*. Les **cares de la Home** són els membres `current` amb foto.

## Receptes
- **Afegir**: nova entrada amb `status: current`, un rol amb font. Comprova duplicats (nom i variants a `aliases`).
- **Passar a antic**: `status: "former"`; si se sap, `to` de l'últim rol. Sense data → avís (no error) fins que es conegui.
- **Canviar de categoria** (p. ex. doctorand → sènior): afegeix un **rol nou al final** (`senior-member`), manté l'antic amb el seu `to`; l'estat segueix `current`.
- **Retirar de la web**: elimina l'entrada de `people.json` i la seva foto de `assets/img/members/`. Només per decisió explícita del responsable (la persona deixa de constar).
- **Verificar**: contrasta amb web personal, ORCID/DBLP/Scholar, web del director o del CVC; posa `verified` amb la data d'avui i anota contradiccions a `notes` (no triïs en silenci).

## Fotos
- Només si la foto ja és pública (web personal o pàgina del grup). Davant del dubte, no es publica.
- Fitxer `assets/img/members/<nom>.jpg`, **quadrat o gairebé**, **≤ 600 px**, idealment < 100 KB. A macOS: `sips -Z 600 origen.jpg --out assets/img/members/<nom>.jpg`.
- Camp `photo` amb el nom del fitxer. Sense foto es mostren les inicials.

## Prohibit
Correus, telèfons, adreces; dades sense font; duplicar persones; escriure a mà `people.html`.

## Sempre al final
`python3 scripts/validate_people.py && python3 scripts/build_site.py && python3 scripts/check_privacy.py` (0 errors). Vegeu `publicar-canvis`.
