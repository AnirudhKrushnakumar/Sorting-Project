import random

def generate_data(size):
    data = [random.randint(1, 100) for _ in range(size)]
    return data

def bubble_sort(data):
    s = 0
    c = 0
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            c += 1
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                s += 1
    return s, c, data

def selection_sort(data):
    s = 0
    c = 0
    n = len(data)
    for i in range(n):
        smallest = i
        for j in range(i + 1, n):
            c += 1
            if data[j] < data[smallest]:
                smallest = j
        if smallest != i:
            data[i], data[smallest] = data[smallest], data[i]
            s += 1
    return s, c, data

def insertion_sort(data):
    s = 0
    c = 0
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            c += 1
            data[j + 1] = data[j]
            s += 1
            j = j - 1
        if j >= 0:
            c += 1
        data[j + 1] = key
    return s, c, data

def compare_algorithms(data):
    pass

def display_results():
    pass



def main():
    pass