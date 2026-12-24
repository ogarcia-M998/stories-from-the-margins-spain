# Prompt: complete a record that is already here

*Addressed to the assistant.* A person, an event or a group is in the database, and something is missing or wrong.

1. See everything we have: `python3 tools/find.py show P-…` (or `E-…`, `C-…`, `F-…`, `L-…`). Note which facts have a page and a quotation, which are marked `catalogue` or `deduced`, and what is absent.
2. Go to its sources, with the shelfmark and the link that `show` prints. **Read the document again. Do not complete a record from its own summary**: if summary and document disagree, the document wins.
3. Look for what is usually left out:
   - places: where they were born, lived, passed through, were held, died, and in which order. An event without a place, or whose place has no role. In the list that `show` prints, look for a place marked `unknown` or `no` where the life story says that something happened to them, and for a step of the life that has no row;
   - dates of facts, apart from the date of the paper;
   - work, wages, rents, debts, dowries, prices, houses;
   - parents, partners, children, godparents, masters, friends;
   - whether they sign, what they speak, how they dress, what they suffer;
   - who said each thing and in which act (`said_in`), who decided (`decided_by`), for whom a lawyer speaks (`on_behalf_of`), the questions put to witnesses (`modality: asked`), the evidence (`proof`), who set it going (`started_by`), what was at stake (`at_stake`);
   - punishments and endings told only in the description of the event;
   - the person's own words.
4. Look for the person in other sources: every spelling, the spouse, the town, the notary, the next generation.
5. Write a new folder in `contributions/` with its report. In the batch, name the existing record by its identifier wherever a key would go (this one is invented):

```json
{"subject":"P-0000000000a1","predicate":"was_in","value":"Zaragoza","presence":"arrived","date":"1625-01","source":"f1","page":"f. 14v","speaker":"self","modality":"alleged"}
```

   The new source goes in `sources`. A document that is already here may be named by its `F-…`.
6. If something in the record is **wrong**, do not enter the right thing beside it in silence. Add to `corrections`: `{"about":"H-…","what":"place","before":"…","after":"…","cause":"misreading","reason":"…"}`. Causes: `python3 tools/find.py codes correction_cause`. If two sources disagree, nothing is wrong: enter the second claim, and both stay.
7. Two records that are one person: say it in `report.md`, under "Joining", with both identifiers, what agrees, what does not, and a probability. Below 95, enter `possibly_same`.
8. An empty field is a correct answer. Say what you looked for and could not find.

To choose what to complete: `python3 tools/find.py gaps`.
