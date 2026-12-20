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
for line in sys.stdin:
    row = line.split()
    if len(row)!=5 or row[0]=='Filename':
        continue
    path, kind, size, used, priority = row
    if int(size)>0:
        devices.append((int(used)/int(size),path,priority))
if not devices:
    print('No active swap devices found')
for ratio,path,priority in sorted(devices,reverse=True):
    print(f'{ratio:.1%} {path} priority={priority}')
