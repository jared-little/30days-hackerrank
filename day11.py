#!/bin/python3

import math
import os
import random
import re
import sys

def get_hourglass_sum(array, row, column):
    sum=0
    sum+=array[row-1][column-1]
    sum+=array[row-1][column]
    sum+=array[row-1][column+1]
    sum+=array[row][column]
    sum+=array[row+1][column-1]
    sum+=array[row+1][column]
    sum+=array[row+1][column+1]
    
    return sum

if __name__ == '__main__':

    arr = []

    for _ in range(6):
        arr.append(list(map(int, input().rstrip().split())))
    max_sum = -64
    for i in range(1,5):
        for j in range(1,5):
            sum = get_hourglass_sum(arr,i,j)   
            if sum > max_sum: max_sum = sum
    print(max_sum)
