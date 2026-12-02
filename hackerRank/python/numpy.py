#!/bin/python3

import numpy

def reverse(arr):
    return numpy.array(arr[::-1], float)

# reshape(arr, (3,3))
def reshape(arr, shape):
    return numpy.reshape(numpy.array(arr, int), shape)

# transpose(matrix)
def transpose(arr):
    return numpy.transpose(numpy.array(arr, int))

# flatten(matrix)
def flatten(arr):
    return numpy.array(arr, int).flatten()

# concatenate((arr1, arr2), axis = 0)
def concatenate(arr, axis=1):
    return numpy.concatenate(arr, axis)

def zeros(shape):
    # Default type is float
    return numpy.zeros(shape, dtype = int)

def ones(shape):
    # Default type is float
    return numpy.ones(shape, dtype = int)

def identity(d):
    return numpy.identity(d)

def eye(n, m, k=1):
    return numpy.eye(n, m, k)

def add(a, b):
    # Alternatively: a + b
    return numpy.add(a, b)

def subtract(a, b):
    # Alternatively: a - b
    return numpy.subtract(a, b)

def multiply(a, b):
    # Alternatively: a * b
    return numpy.multiply(a, b)

def floor_divide(a, b):
    # Alternatively: a // b
    return numpy.floor_divide(a, b)

def divide(a, b):
    # Alternatively: a / b
    return numpy.divide(a, b)

def mod(a, b):
    # Alternatively: a % b
    return numpy.mod(a, b)

def power(a, b):
    # Alternatively: a ** b
    return numpy.power(a, b)

def sum(arr, axis=None):
    return numpy.sum(arr, axis)

def prod(arr, axis=None):
    return numpy.prod(arr, axis)

def min(arr, axis=None):
    return numpy.min(arr, axis)

def max(arr, axis=None):
    return numpy.max(arr, axis)

def mean(arr, axis=None):
    return numpy.mean(arr, axis)

def var(arr, axis=None):
    return numpy.var(arr, axis)

def std(arr, axis=None):
    return numpy.std(arr, axis)

def dot(a, b):
    return numpy.dot(a, b)

def cross(a, b):
    return numpy.cross(a, b)

def matmul(a, b):
    return numpy.matmul(a, b)

def inner(a, b):
    return numpy.inner(a, b)

def outer(a, b):
    return numpy.outer(a, b)

if __name__ == '__main__':
    n = int(input())
    a = numpy.array([list(map(int, input().split())) for _ in range(n)])
    b = numpy.array([list(map(int, input().split())) for _ in range(n)])
