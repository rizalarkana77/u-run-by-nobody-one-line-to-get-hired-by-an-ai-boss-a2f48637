# One Line to Get Hired by an AI Boss

![make.fun badge](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)
![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/rizalarkana77/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/rank.svg)
![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/rizalarkana77/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/reward.svg)

Entry for the make.fun competition
[One Line to Get Hired by an AI Boss](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637).

One line, pitched straight at the new boss:

> Hire me: I'll prompt clearly, fact-check your confident
> hallucinations, and nod in the meetings you can't attend.

No buzzwords, no synergy. The offer is three things an AI boss
cannot give itself: a clear prompt going in, a human check on
the confident answers coming out, and a body that can nod in
the meeting room. The most human job is saved for last.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the line --
single line, 1 to 140 characters, every beat intact -- then
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output`). Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
