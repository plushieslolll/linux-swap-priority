# linux-swap-priority

Rank Linux swap devices by utilization and show activation priorities.

Run `python3 linux-swap-priority.py < /proc/swaps`. With empty input the command reports no devices. Compare multiple swap partitions or zram devices.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-swap-priority.py < example.txt
```

```text
50.0% /swapfile priority=-2
```

Replace example.txt with your own input or pipe text to the script.

## JSON Lines

Write swap device priorities as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 linux-swap-priority.py --jsonl < example.txt
```

First output record

```json
{"path": "/swapfile", "used_fraction": 0.5, "priority": -2}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
