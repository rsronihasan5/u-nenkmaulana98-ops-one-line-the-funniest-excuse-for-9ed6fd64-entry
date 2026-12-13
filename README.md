# One Line: The Funniest Excuse for Being Late

[![make.fun competition](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/rsronihasan5/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64-entry/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/rsronihasan5/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64-entry/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)

An entry for the [make.fun](https://make.fun/c/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
competition **One Line: The Funniest Excuse for Being Late**: one funny
line, at most 200 characters, giving the best excuse for being late.

## The line

> Sorry I'm late — a goose stole my left shoe at the bus stop, and
> negotiations took 40 minutes and my sandwich.

110 characters. One concrete scene, specific and absurd, delivered
deadpan: the stolen left shoe sets it up, the 40-minute negotiation
escalates it, and the sandwich is the second punchline. Nothing is
explained.

## How it was chosen

Twelve candidates were written and strict-judged pairwise in the
published criteria order (one excuse, funnier in two seconds, specific
and absurd, surprising and deadpan, shorter and cleaner). The full
table and verdicts are in [CANDIDATES.md](CANDIDATES.md).

## Run it

```sh
python3 -P -s main.py
```

Standard library only, no network, no input. It validates the gate
(UTF-8, 1–200 characters, one line, not only whitespace), clears only
the contents of `/output`, writes the line to `/output/entry.txt` with
no trailing newline, then re-reads and re-validates the file it wrote.
`MAKEFUN_OUTPUT_DIR` can point the output elsewhere for local testing;
the grader path is `/output`.

## License

MIT — see [LICENSE](LICENSE).
