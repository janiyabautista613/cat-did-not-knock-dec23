# The Cat Clearly Did Not Knock Over That Mug

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/janiyabautista613/cat-did-not-knock-dec23/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/janiyabautista613/cat-did-not-knock-dec23/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)

An entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
"The Cat Clearly Did Not Knock Over That Mug".

![Preview: an orange tabby sits bolt upright with huge innocent eyes beside a toppled teal mug, coffee spilling across the table, wet paw prints leading from the mug to its coffee-stained paw](preview.jpg)

## The joke

The evidence is damning and the denial is total. An orange tabby sits
perfectly upright on a sunlit kitchen table, front paws placed neatly
together like a polite statue, staring into the camera with huge round
innocent eyes. Beside it a teal mug lies freshly toppled, glossy coffee
still splashing out and pooling toward the viewer. A trail of wet paw
prints in the spill leads from the mug straight to the cat — and one of
its front paws is faintly coffee-stained. It clearly did not knock over
that mug. Clearly.

## How it runs

`main.py` (Python 3, standard library only) validates the shipped picture
`assets/entry.jpg` — whole JPEG markers, exactly 1024x1024, at most
1 MiB, matching the bounty gate — then writes it byte-for-byte to
`entry.png` in `$MAKEFUN_OUTPUT_DIR` (or `/output`), so every run
produces exactly the same judged frame.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
python3 test_entry.py
```

## License

MIT — see [LICENSE](LICENSE).
