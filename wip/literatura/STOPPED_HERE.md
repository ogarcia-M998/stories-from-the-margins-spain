# Stopped here, 26 December 2026 (usage limit)

Working notes. Delete this folder before the pull request is merged.

Done: `tools/check_works.py` (written, not yet run on a file); check_batch.py and check_arguments.py skip `works.json`; `git.py` holds all of La gitanilla (work, editions, passages, characters, episodes, portrayals).
`gen.py` builds `contributions/literatura-gitanos-judios-chuetas-01/works.json` and `report.md`. It expects these files in /tmp/work and /tmp/work/g.

To do:
1. Write `rest.py` (La rosa de pasión, Los muertos mandan, Gloria, Asamblea general), `head.md` and `tail.md` (what was not read, what was not found, what has no field).
   Images: AU405 n(p+37); losmuertosmandan00blas n(p+1); gloria00prez I n(p+7), II n(p+271); escenasandaluzas00estb n(p+13).
   Pages seen on the image: rosa 242, 243, 246, 247, 250, 251, 252; muertos 92, 96-103, 105, 106, 109, 110, 118, 125, 131; Gloria I 244, 250, II 104-106, 160, 219, 220, 230; Asamblea 298, 300.
   Links to the database: La rosa -> E-07a0cecd209c, E-b62d35ec7e62 (La Guardia trial); Los muertos -> P-17db3f1799c8 (Rafael Valls), F-4e1e06d8818a (Garau), E-ba13aac426d4.
   No literal "raza gitana" found in seven texts. "raza judía": Gloria II p. 230, said by Daniel's mother.
2. Check who is spoken to in every quotation of La gitanilla against the text (two were wrong and are corrected: f. 34r is said to the old woman, f. 35v to Andrés in jail).
3. Write docs/WORKS.md and WORKS.es.md; link them from prompts/README.md, prompts/recipes.md, contributions/README.md and the line on novels in prompts/full-prompt.md; add check_works.py to checks.yml.
4. Run check_works, check_batch, no_worse; open the pull request; merge when green; tell the release, design, discourses and website threads.
