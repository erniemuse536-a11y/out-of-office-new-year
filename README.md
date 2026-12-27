# Out of Office for New Year's Day

[![make.fun · u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![rank](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/erniemuse536-a11y/out-of-office-new-year/rank.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![reward](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/erniemuse536-a11y/out-of-office-new-year/reward.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)

A tiny Python program that writes one single-sentence out-of-office reply for New Year's Day to `/output/entry.txt` (UTF-8, one line, 1-280 characters).

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program validates the line (length, single line, no leading/trailing whitespace or control characters), writes it with a trailing newline, sets mode 644, reads it back to verify, and prints the line.

## License

MIT