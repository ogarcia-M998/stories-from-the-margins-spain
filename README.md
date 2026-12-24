# Stories from the Margins – Spain

**A research project and living database of marginalized communities and individuals in Spanish history**

This repository contains the ongoing work of documenting people, families, events, and networks belonging to historically marginalized groups in Spain, with a primary focus on the Early Modern period (extending into the Middle Ages and the contemporary era).

### Core communities currently prioritized
- Chuetas / Xuetes (Mallorca)
- Agotes / Cagotes
- Quincalleros and other itinerant metalworkers
- Mercheros
- Moriscos and crypto-Muslims
- Conversos and crypto-Jews
- Other groups marked by exclusion, “impure blood”, itinerancy, or stigma

### Project pillars

1. **Theoretical foundation**  
   Built on Michel Foucault’s epistemology of power-knowledge, biopolitics, the production of the abnormal, and the rational/irrational – inside/outside dualities that solidify in modernity as mechanisms of control. Expanded with related thinkers (Agamben, Deleuze, Elias, Bourdieu, etc.).

2. **Structured database**  
   - People (with biographical data, group affiliations, places, sources)  
   - Events (especially those that produce or reinforce marginality)  
   - Genealogical and probabilistic links  
   - Detailed primary-source references  
   See [docs/SCHEMA.md](docs/SCHEMA.md).

3. **Methodology**  
   Systematic extraction from digitized primary sources (protocols, inquisitorial records, parish books, account books, etc.) using multi-agent AI workflows, followed by critical verification and structuring.

4. **Future goals**  
   - Interactive map and timeline visualization  
   - Open, queryable dataset  
   - Clear documentation of uncertainty and source criticism

### The database today: release 6.0.1

| | |
|---|---|
| People | 9,844 (8,890 with a name) |
| Events | 4,521 |
| Statements, each with its source | 62,850 |
| Sources | 3,333 |
| Passages copied from documents | 5,800 |
| Sums of money | 2,127 |

People appear with their full names, as the sources give them.

**Read this before counting anything.**

- It is what we have read, not a sample of the past. A rise in one decade may be a rise in our reading.
- A group name is what somebody called somebody. It does not say what the person was, and a surname proves nothing.
- Documents were read, entered and summarised by AI models under human direction. No person has checked most of it. The fields `verification`, `evidence`, `assumed` and `derived` say how far each row can be trusted.
- Most statements have no transcription yet: 5,141 are tied to words copied from their document.
- Summaries are in Spanish. The labels of the codes are in Spanish and English.
- Coordinates come from an AI model and have not been checked.

### Repository structure

- `data/` → the database: one SQLite file, the same tables as JSON Lines, a graph, and a dictionary. Start with [data/README.md](data/README.md)
- `docs/` → [how the database is built and why](docs/SCHEMA.md), and [every field and code](docs/data-dictionary.md)
- [CONTRIBUTING.md](CONTRIBUTING.md) → how to correct or add something

### Status
The design has passed through five rounds of critical review. The data keeps growing and has known gaps.

### License
[Creative Commons Attribution-NonCommercial 4.0 International](LICENSE) (CC BY-NC 4.0). You may share and adapt the data and texts of this project if you give credit, and **not for commercial purposes**. For commercial use, ask first by opening an issue.

Words copied from archives and books keep the terms of whoever holds them.

### Citation
If you use this work, please cite the repository and acknowledge the project “Stories from the Margins – Spain”, release 6.0.1. For a single fact, cite its source (shelfmark and page) and its identifier `H-…`.
