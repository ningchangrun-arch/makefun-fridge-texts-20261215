# The Cheese Thinks It's the Problem

[![make.fun competition](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/c/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/ningchangrun-arch/makefun-fridge-texts-20261215/rank.svg)](https://make.fun/c/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/ningchangrun-arch/makefun-fridge-texts-20261215/reward.svg)](https://make.fun/c/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

Everyone knows the 3am fridge visit: the door opens, the light spills out, you stare at the shelves like they might have rearranged themselves since the last look, and then you close it again having taken nothing. The line leans on that exact loop. The fridge has been counting — four times — and its tone is not angry, just dry and a little needy, the way a partner might mention you have checked your phone through dinner.

The second beat shifts the embarrassment onto the cheese. Instead of the fridge accusing you directly, it reports, almost apologetically, that the cheese is starting to take the rejection personally. That small act of anthropomorphism makes the kitchen feel awake and quietly observant after midnight, and it lets the reader recognise themselves without being scolded. It is the fridge as a reluctant messenger for the food you keep not choosing.

## How it works

`main.py` composes the message from its two clause parts, validates that the result is a single non-blank line between 1 and 280 characters, creates the output directory if needed, and writes the line as UTF-8 to `/output/entry.txt` with `0644` permissions. It then prints the line and its character count so a run can be checked at a glance.

## Run

```sh
python3 main.py
```

For a local test without writing to `/output`, override the destination:

```sh
ENTRY_OUTPUT=/tmp/fridge-entry.txt python3 main.py
cat /tmp/fridge-entry.txt
```

## License

Released under the MIT License — see [LICENSE](LICENSE) for the full text.
