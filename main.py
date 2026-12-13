import random
from graph import plot_trial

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
    bubble_data = data.copy()
    selection_data = data.copy()
    insertion_data = data.copy()

    bubble_swaps, bubble_comparisons, bubble_sorted = bubble_sort(bubble_data)
    selection_swaps, selection_comparisons, selection_sorted = selection_sort(selection_data)
    insertion_swaps, insertion_comparisons, insertion_sorted = insertion_sort(insertion_data)

    results = {
        "Bubble Sort": {
            "Swaps": bubble_swaps,
            "Comparisons": bubble_comparisons,
            "Sorted Data": bubble_sorted
        },
        "Selection Sort": {
            "Swaps": selection_swaps,
            "Comparisons": selection_comparisons,
            "Sorted Data": selection_sorted
        },
        "Insertion Sort": {
            "Swaps": insertion_swaps,
            "Comparisons": insertion_comparisons,
            "Sorted Data": insertion_sorted
        }
    }

    return results

def display_results(results):
    for algorithm, metrics in results.items():
        print(f"{algorithm}:")
        print(f"  Swaps:        {metrics['Swaps']}")
        print(f"  Comparisons:  {metrics['Comparisons']}")
        print(f"  Sorted Data:  {metrics['Sorted Data']}")
        print()

def main():
    size = int(input("Enter the size of the data to sort: "))
    data = generate_data(size)
    # data = [1, 2, 5, 4, 3, 6, 7, 8]
    print(f"Generated Data: {data}\n")

    results = compare_algorithms(data)
    display_results(results)

    print("Opening graph...")
    plot_trial()


if __name__ == "__main__":
    main()
