# SOL Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/tenma325/sol-tomorrow-sharpest-call-2/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/tenma325/sol-tomorrow-sharpest-call-2/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

My submission for the make.fun bounty [SOL Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4) lives in this repository.

The whole entry fits in a single sentence. It states where SOL will close tomorrow, 11 December — $148.20, quoted to the cent so there is no room to argue about rounding — and it gives one reason only: the first spot SOL ETF options print drawing sidelined dip-buyers into the bid ahead of the New York open. Because there is no range, no hedge word and no second catalyst, tomorrow's closing print either confirms the call or it does not.

## Running the entry

```bash
python3 main.py
```

Running the script first breaks the sentence into its parts — subject, day, level and catalyst — and checks that each part is present and sharp. Only then does it write the entry, followed by a trailing newline, to `/output/entry.txt` and print the same sentence to the console.

## License

MIT — see `LICENSE`.
