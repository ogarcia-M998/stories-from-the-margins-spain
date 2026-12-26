# Two towns called San Sebastián

26 December 2026. Made by Claude (claude-opus-5-6) under the direction of Óscar.

Release 6.0.50 had an error in its places. The contribution on the people freed in Puerto Rico in 1872 and 1873 wrote «San Sebastián» for the town of that island, and the name alone took with it 12 events and 42 claims that are about San Sebastián in Gipuzkoa. The thread that keeps the web observatory found it before the site used the release. No text was wrong, only the point on the map.

- The four claims about Puerto Rico now say «San Sebastián (Puerto Rico)». The source is the one that they already cite.
- Every event and claim about Gipuzkoa is back at its place.
- `tools/check_batch.py` refuses a place name that already means another place, the program that merges places stops, and `tools/no_worse.py` counts as a loss whatever moves more than 40 km to another place without a correction.

It adds no person, event or claim. The comparison with release 6.0.49 found no other name that had changed its place.
