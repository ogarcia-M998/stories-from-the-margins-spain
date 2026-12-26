# Enrichment brief: adding to a batch that is already in

1. Read [EXTRACTION_GUIDE.md](EXTRACTION_GUIDE.md) and [DECISION_RULES.md](DECISION_RULES.md) whole.
2. For each batch on your list, read it and read its reports (field `reports`) whole, corrections and refutations first.
3. Copy it to `incoming/` with the same name, and work there. **Keep every `id`.** The build refuses a new version that loses a record or a claim.
4. You may complete a claim (its page, its speaker, its quotation, its penalties) and add claims, persons and events. If something is wrong, do not change it in silence: use `tools/correct.py`, or a decision.
5. Look for what is usually left out: work, wages, rents, debts, dowries, prices, houses, signing, hunger, journeys and their order, stays, friends, what each speaker says about somebody's will, and ordinary days.
   Above all, for each case: in what act each thing was said (`said_in`), who decided (`decided_by`), for whom a lawyer speaks (`on_behalf_of`), the questions put to witnesses (`modality: asked`), the evidence (`proof`), who set it going (`started_by`), what was at stake (`at_stake`), and the punishments that are told only in the description of an event.
6. An empty field is a correct answer. Do not force a code.
7. Check the batch: `python3 tools/validate.py incoming/<batch>.json`.
8. Take 15 of your additions at random and compare them with the report: who pays, who speaks, charge or ruling, where. If two or more are wrong, go over everything of that kind.
9. Say in 200 words what you added, what was wrong and what fits no field.
