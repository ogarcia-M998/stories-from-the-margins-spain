# The bot on X

Posts one life story at random on [@HsDLosMargenes](https://x.com/HsDLosMargenes), in Spanish, with a link to the person's page. It runs on GitHub Actions and **is off** until somebody turns it on.

## What it may tell

It only posts sentences that are already in [`stories.tsv`](stories.tsv), one story on each line: anybody can read all of them beforehand. No AI takes part when it runs. An AI wrote the sentences from the life stories in the database; they were not compared with the original documents.

A story is fit only if, in the published database:

- the person has a name and a written life story;
- the documents were read on their image, and some of their words are copied;
- nothing said about the person rests on a study, a catalogue, an index or a search;
- nothing about them is disputed or provisional;
- everything happened before 1901.

`python3 bot/x_bot.py check` tests this, and the bot tests it again before each post. This keeps weak claims out. It does not prove that the reading is right.

## How to add a story

`python3 bot/x_bot.py fit` lists the people whose story can still be written. Add a line to `stories.tsv`: identifier, tab, text. Keep who says each thing, say what is not known, and do not tell more than the database does. A story that has gone out is not repeated; when none is left the run fails, and GitHub sends a notice.

## Turning it on

1. On X, sign in to the [developer console](https://console.x.com), create an app with permission to **read and write**, and buy credit. Set a spending limit. A post with a link costs $0.20 (December 2026).
2. On X, turn on the "Automated" label and say in the profile who runs the account. X asks for both.
3. In this repository, Settings → Secrets and variables → Actions → **Secrets**: `X_API_KEY`, `X_API_SECRET`, `X_ACCESS_TOKEN`, `X_ACCESS_SECRET`. Never write them in a file, an issue or a chat.
4. Same page → **Variables**: `X_BOT_ON` with the value `true`. Any other value, or deleting it, stops the bot.

It posts on Mondays, Wednesdays and Fridays at 17:17 UTC. The hour is in [`x-bot.yml`](../.github/workflows/x-bot.yml). What has been posted is kept in the branch `x-bot-log`.

To see examples without posting: Actions → X bot → Run workflow, or `python3 bot/x_bot.py show 5`.
