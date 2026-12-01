#!/bin/python3

import numpy

def reverse(arr):
    return numpy.array(arr[::-1], float)

def reshape(arr, shape):
    return numpy.reshape(numpy.array(arr, int), shape)
    
if __name__ == '__main__':
    arr = input().strip().split(' ')
    result = reshape(arr, (3,3))
    print(result)
