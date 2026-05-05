#!/bin/python3

import math
import os
import random
import re
import sys



if __name__ == '__main__':
    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))
    out_array = str(arr[::-1])
    out_array = out_array.replace('[','').replace(']','').replace(',','')
    print(out_array)
