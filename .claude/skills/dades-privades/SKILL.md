---
name: dades-privades
description: Com treballar amb informació que NO pot ser al repositori públic de HuPBA (backups, correus, credencials, fonts en brut, esborranys) mantenint-la en local i fora de git, i com fer servir aquestes dades per actualitzar la web sense filtrar-les.
---
# Dades privades (fora del repositori)

**Principi**: el repositori només conté el que ja es mostra a la web. Tot el que sigui més (fonts en brut amb correus, còpies de seguretat, credencials, notes internes, esborranys) viu **fora del repo**, en local, i només en surt el resultat **ja públic**.

## On és la part privada
Per convenció, en una carpeta germana del repositori o, dins del repo, a **`.local/`**, que és al `.gitignore` i **mai es puja**. Cada persona manté la seva. Exemple d'organització:
```
.local/
  fonts/        còpies en brut de pàgines font (web del director, CVC, Wayback)
  backups/      còpies de seguretat del WordPress antic
  notes/        decisions i esborranys interns
  credencials/  tokens i contrasenyes (millor un gestor de contrasenyes)
```

## Què mai entra al repositori
Correus i telèfons de persones, credencials/tokens/claus, bases de dades i còpies de seguretat, notes internes, dades de persones que no són ja públiques. `scripts/check_privacy.py` i el CI ho vigilen (correus, secrets, `.local/`), però **no substitueix el judici**.

## Flux per actualitzar dades amb fonts privades
1. Baixa o guarda la font en brut a `.local/fonts/` (mai al repo).
2. Extreu només els camps **públics** (nom, rol, web, enllaços acadèmics, dates, fonts).
3. Aplica'ls a `data/people.json` amb la skill `gestionar-persones` (font = URL pública, no el fitxer local).
4. Valida i fes la PR (`publicar-canvis`).
5. Si una font conté correus: **no els copiïs enlloc del repo**, ni a `notes` ni a missatges de commit.

## Si cal compartir material privat entre persones
Opcions (de menys a més formal): (a) cadascú el recull en local seguint aquesta guia; (b) un **repositori privat separat** de l'organització (p. ex. `HuPBA/web-privat`) per a fonts en brut compartides, **mai credencials**; (c) un gestor de contrasenyes per a accessos. El repositori públic no depèn de cap d'aquestes opcions per construir-se.

## Per a agents
- No llegeixis ni escriguis fora del repo si la tasca no ho demana; mai pugis res de `.local/`.
- Quan una tasca necessiti dades privades i no les tinguis, demana-les a la persona en lloc de buscar-les.
