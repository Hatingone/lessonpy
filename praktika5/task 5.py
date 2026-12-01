import math

def greedy_algorithm(amount, nominal):
    count = amount // nominal
    remainder = amount % nominal
    return count, remainder

