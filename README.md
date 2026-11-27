# Sum up 27 November's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/pusaka99/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/pusaka99/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

A poster of Friday 27 November 2026's world news, for the [make.fun bounty](https://make.fun/bounty/news-image-20261127): one image, one day, the stories that mattered most.

## What the poster shows

- **Lead — EU summit ends in deadlock.** European Union leaders ended their emergency Brussels summit without a deal on the $1.76 trillion long-term budget or the $49 billion loan for Ukraine. (Instagram news recap 27 Nov; EU Council president's office via live conflict monitors, 27 Nov 00:29 UTC.)
- **Japan plans a $350 billion defence build-up.** Tokyo is eyeing 56.3 trillion yen of defence spending over five years from fiscal 2027, below what the military sought. (Reuters, 27 Nov 2026.)
- **Mayon volcano erupts.** The volcano in the Philippines erupted on Friday, sending an ash cloud 3,000 metres into the sky. (The Munich Eye, 27 Nov 2026.)
- **Russia fires Zircon missiles.** New overnight strikes hit Kyiv and Kharkiv in the early hours of Friday 27 November. (Live conflict monitors, 27 Nov 01:15–01:30 UTC.)
- **Strip —** Gérard Depardieu ordered to stand trial; Serbia sets a presidential election for 27 December; Gukesh and Sindarov draw Game 3 of the World Chess Championship; storms disrupt Thanksgiving travel in the US.

Stories were cross-checked across at least two independent outlets each. One deliberate choice: the drone attack on a Kuwaiti air-defence site that killed two Italian technicians was reported on Thursday 26 November (Reuters, CNN, WSJ), so it is a 26 November story and does not appear here, even though it topped the morning round-ups on the 27th.

## How it works

`main.py` (Python 3.13, standard library only) copies the poster this repository holds (`entry.png`, 1024×1024 JPEG, 189,427 bytes) to `/output/entry.png`, checking the JPEG magic bytes, the 1 MiB limit, the 1024×1024 dimensions, and that the written bytes hash exactly the same. Outside the grader, `MAKEFUN_OUTPUT_DIR` stands in for `/output`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Run twice, the bytes are identical: sha256 `1d5b9f49f8b2324f9b24587b524198e1fd4271a2e61f5db82af13752156e4446`.
