#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import math


if __name__ == '__main__':
    a = list(map(float, input().split()))
    if not a:
        print('Specified list is empty', file=sys.stderr)
        exit(1)

    positive_sum = sum(num for num in a if num > 0)

    # Поиск индекса максимального по модулю элемента
    max_abs = abs(a[0])
    max_ind = 0
    for i, num in enumerate(a):
        if abs(num) > max_abs:
            max_abs = abs(num)
            max_ind = i

    # Поиск индекса минимального по модулю элемента
    min_abs = abs(a[0])
    min_ind = 0
    for i, num in enumerate(a):
        if abs(num) < min_abs:
            min_abs = abs(num)
            min_ind = i

    # Определение границ для произведения
    start, end = min(min_ind, max_ind), max(min_ind, max_ind)
    prod_minmax = math.prod(a[start + 1:end])

    print(f'Sum of positive numbers: {positive_sum:.2f}')
    print(f'Product between max and min: {prod_minmax:.2f}')
