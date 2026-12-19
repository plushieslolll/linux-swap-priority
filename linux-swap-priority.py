#!/usr/bin/env python3
"""Rank Linux swap devices by utilization and show activation priorities"""
import sys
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
