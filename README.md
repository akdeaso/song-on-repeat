# Roxanne (The Police): 311 night-bus rides home, replaying the first two seconds for Sting's laugh after he sat on the piano; my left earcup foam split, so he laughs in my right ear only.

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/akdeaso/song-on-repeat/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/akdeaso/song-on-repeat/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

Entry for the make.fun bounty "The Song on Repeat in Your Headphones the Longest":
https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63

## The line

The song is Roxanne by The Police. In its first two seconds, before the guitar
comes in, you can hear Sting sit down on the studio piano by accident and
laugh. The band kept that take. On 311 night-bus rides home I kept rewinding to
those two seconds, until the foam on my left earcup split and the laugh only
came through my right ear. The line is short on purpose: one song, one number,
one second-by-second habit, and the wear it left behind.

## Run

```sh
python3 main.py
```

This writes the single entry line (186 characters, UTF-8) to `/output/entry.txt`,
creating `/output` if needed. Before writing, `main.py` checks the line
(1-200 characters, one line, plain ASCII, replay detail present). It uses only
the Python 3 standard library and is deterministic, with no network access.

## License

MIT, see [LICENSE](LICENSE).
