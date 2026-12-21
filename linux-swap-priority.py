#!/usr/bin/env python3
"""Rank Linux swap devices by utilization and show activation priorities"""
import sys

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 linux-swap-priority.py < /proc/swaps")
    print(__doc__)
    print('Run python3 linux-swap-priority.py < /proc/swaps. With empty input the command reports no devices. Compare multiple swap partitions or zram devices.')
    print('Example: python3 linux-swap-priority.py < example.txt')
    sys.exit(0)

devices = []
for number, line in enumerate(sys.stdin, 1):
    row = line.split()
    if not row or row[0] == 'Filename':
        continue
    try:
        path, kind, size, used, priority = row
        size, used, priority = int(size), int(used), int(priority)
    except ValueError:
        sys.exit(f'Invalid swap entry on line {number}')
    if not 0 <= used <= size:
        sys.exit(f'Invalid swap usage on line {number}')
    if size:
        devices.append((used / size, path, priority))
if not devices:
    print('No active swap devices found')
for ratio,path,priority in sorted(devices,reverse=True):
    print(f'{ratio:.1%} {path} priority={priority}')
