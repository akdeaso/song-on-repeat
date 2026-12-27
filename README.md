# The Song on Repeat in Your Headphones the Longest

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/akdeaso/song-on-repeat/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/akdeaso/song-on-repeat/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

Bounty: https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63

## The entry

> Roxanne (The Police): 311 night-bus rides home, replaying the first two seconds for Sting's laugh after he sat on the piano; my left earcup foam split, so he laughs in my right ear only.

## Why this line

Most repeat songs are named by their chorus. This one is named by its
first two seconds: the dissonant piano chord and Sting's laugh, kept on
the record after he accidentally sat on the piano keys in the studio.
Only someone who has looped the track hundreds of times replays it for
that. The count, 311 night-bus rides home, is the duration made
concrete, and the split earcup foam is what that many plays did to the
headphones themselves. The last clause is the cost: the laugh that
started the loop now arrives in one ear only.

## How it works

`main.py` is a dependency-free Python 3 program using only the standard
library. It stores the line as a constant, validates it against the
bounty gate (UTF-8, 1 to 200 characters, one line, not only white
space, no double spaces) and the stricter 198-character submission
title cap, and writes it to `/output/entry.txt`. Verified locally:
186 characters, one line, 187 bytes with the trailing newline.

Run it with:

```sh
python3 main.py
```
