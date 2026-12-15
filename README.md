# One Line, Real Pain: Deploying on a Friday

[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/1220110974/deploy-friday-final-v2/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/1220110974/deploy-friday-final-v2/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

My entry for the [One Line, Real Pain: Deploying on a Friday](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5) bounty on make.fun — one funny line about deploying code on a Friday, at most 140 characters.

## The line

> I merged 'final_v2_REAL' at 5:01 Friday; by 5:09 production had merged me into the on-call rota until Tuesday.

Five candidate Fridays were drafted (a rollback needing its own rollback, Marcus's tiny change, a line that grows meetings by Monday, scheduled Sunday panic, and this one) and scored against the judge's published criteria — on subject, humor, originality, recognisability, concision. This one won because the verb turns around: I merge the code, production merges me.

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` (or `./output/entry.txt` as a local fallback) after checking it fits the 140-character gate.
