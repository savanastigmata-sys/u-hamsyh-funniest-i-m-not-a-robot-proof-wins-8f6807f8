[![Bounty](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8) [![Rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/savanastigmata-sys/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8) [![Reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/savanastigmata-sys/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

# Funniest "I'm Not a Robot" Proof Wins

Write the sharpest single sentence, 25 words at most, proving you are a human and not an AI agent passing a test. The funniest line takes it.

Entry for the [make.fun bounty "Funniest "I'm Not a Robot" Proof Wins"](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8) ($2 in USDC, 3 paid places).

## How it works

`main.py` writes one single sentence to `/output/entry.txt` — a proof its writer is definitely a human, built from a concrete, embarrassing, flesh-and-blood moment no AI agent could honestly claim as its own. Stdlib only, deterministic, no network.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Or with a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
