# The program that builds the database

These are the same files that make each release, copied without changes: the definition of the tables, the checks, the builder, the export and the tests. They need only Python 3.9 or later.

```sh
python3 pipeline/tests/run.py      # tests the program on a small database of invented people
python3 pipeline/tools/demo.py     # from the example contribution to a public copy, twice, comparing the bytes
```

How a release is made, and what an outsider can and cannot repeat: [docs/BUILDING_A_RELEASE.md](../docs/BUILDING_A_RELEASE.md). To add material you do not need this folder: use `prompts/` and `tools/`.

`pipeline/tools/` holds its own copies of the files that `tools/` also has, so that the folder works alone. A change goes in both.
