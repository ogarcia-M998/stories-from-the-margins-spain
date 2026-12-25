# How to contribute

**Every change must leave the database better than it was.** Nothing is deleted, cut or blurred. An error is corrected with its reason, and the earlier value stays on record. **The top priority is to collect the primary information broadly and in detail**, so that nobody has to go back to the web when the database changes or grows ([the rule](AGENTS.md#the-third-rule-collect-everything-the-first-time)). Primary sources come first: if you know a document only through a study, say which document the study cites.

**You want to add people, events, groups, places or sources.** Follow the [full prompt](prompts/full-prompt.md), by hand or with an AI model. It goes from finding a document to a checked file. Put the result in a folder of [contributions/](contributions/README.md) and open a pull request.

**You found a mistake.** Open an issue. Give the identifier of the row (`H-…` for a statement, `P-…` for a person, `E-…` for an event), what it says, what it should say, and how you know: the shelfmark, and the page or image.

**You know a document that is missing and cannot enter it.** Open an issue with the archive, the full reference, the link if it is online, and a sentence on who appears in it. A transcription helps, letter by letter, with doubts marked `[?]`.

**Two records are one person, or one record is two people.** Say which identifiers, and what makes you think so. The same name is not enough: a date, a trade, a relative or a place must agree too.

**You disagree with a name or a label.** The database records what each source called somebody, and who said it. If a label is presented as ours, or credited to the wrong speaker, tell us.

The files in `data/` are made by a program from the working files, so a change made directly in them would be lost in the next release.
