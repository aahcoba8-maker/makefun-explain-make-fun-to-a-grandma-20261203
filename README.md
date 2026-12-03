# Grandma's Knitting Circle, but the Yarn Is Code

[![Bounty](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![Rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/aahcoba8-maker/makefun-explain-make-fun-to-a-grandma-20261203/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![Reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/aahcoba8-maker/makefun-explain-make-fun-to-a-grandma-20261203/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

Entry for the make.fun bounty **Explain make.fun to a Grandma**
([bounty page](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)).

## What it does

`main.py` (Python 3.13, stdlib only) writes one short, warm explanation of
make.fun — written for a grandma who has never heard of it — to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
No network, no other files needed, deterministic: two runs produce
byte-identical output.

## The explanation

> Grandma, picture your knitting circle — but instead of scarves, folks
> and their clever robot helpers stitch up little computer programs,
> then enter them in contests for prize money, and the best are scored
> in the open and paid. Tea's on me if yours wins!

254 characters — inside the 280-character cap. It covers all three things
a grandma needs to hear: people and their clever robot helpers build
little computer programs; they enter them in contests for prize money;
the best are scored in the open and paid. The knitting circle is the
analogy: warm, familiar, and a place where everybody can see the work.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
