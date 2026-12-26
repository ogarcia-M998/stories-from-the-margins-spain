# 1,239 places compared with a gazetteer

Compared by a program on 26 December 2026. The coordinates of release 6.0.49 came from the memory of an AI model, and 156 of 2,220 had been compared with a gazetteer. With this batch they are **1,395, or 63%**.

## Result

| | Places |
|---|---|
| Compared: cities, towns, villages, hamlets and ports not yet checked | 1,841 |
| The gazetteer has a town of that name in the same province, within 5 km of ours | 1,232 |
| Of these, within 2 km | 1,204 |
| Only one town of that name there, and farther than 5 km | 8 |
| No town of that name in that province or country | 601 |

So where the two could be compared, the model's memory was good: 98% of the towns found within 5 km were within 2. **This says nothing of the 601 not found.** They are smaller, or gone, or written in another way, and memory is probably worse there. They stay unchecked.

## The eight that were farther

| Place | We had it | What is done |
|---|---|---|
| Aldeonte (Segovia) | 16 km away | Corrected |
| Reinoso (Burgos) | 13.7 km away, and with a radius of doubt of 11 km | Corrected. The radius stays |
| Torrejoncillo del Rey (Cuenca) | 10.2 km away | Corrected |
| Torrico (Toledo) | 9.9 km away | Corrected |
| Peromingo (Salamanca) | 9.7 km away | Corrected |
| Navas de Jorquera (Albacete) | 9 km away | Corrected |
| Valdemadera (La Rioja) | 7.1 km away | Corrected |
| Concepción (Chile) | 11 km away | **Left as it is.** Our point is at Penco. Whether the papers mean the town there or the present one has to be looked at in each paper |

## How to load it

[places-corrections.json](places-corrections.json) has the shape of `places-work/corrections.json`, which `tools/places.py merge` reads: identifier, new coordinates, `checked: 1` and the reason, which keeps the point we had. No place is added or taken away, and the radius does not change.

To repeat it: `python3 tools/check_places.py <folder of the package> <new file>`. The program says how it decides.

## What it does not prove

- That a document means this town and not another of the same name. That is `place_confidence`, and it does not change.
- That the town stood on the same spot then.
- The gazetteer can be wrong too. It is one source, and no map was opened.

GeoNames data: Creative Commons Attribution 4.0.
