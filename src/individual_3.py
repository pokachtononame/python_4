#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys


if __name__ == '__main__':
    t = tuple(map(int, input().split()))
    
    if not t:
        print("Specified tuple is empty", file=sys.stderr)
        exit(1)

    t_reversed = t[::-1]
    last_index = t_reversed.index(t[0])
    repeats_num = len(t) - last_index

    print(f"Number of repeating elements: {repeats_num}")
    print(f"Elements after last repeating element: {t[repeats_num:]}")
