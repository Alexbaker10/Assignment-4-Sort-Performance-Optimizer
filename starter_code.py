"""
Sorting Assignment Starter Code
Implement five sorting algorithms and benchmark their performance.
"""

import json
import time
import random
import tracemalloc

# ============================================================================
# PART 1: SORTING IMPLEMENTATIONS
# ============================================================================

def bubble_sort(arr):
    """
    Sort array using bubble sort algorithm.
    """
    result = arr.copy()
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def selection_sort(arr):
    """
    Sort array using selection sort algorithm.
    """
    result = arr.copy()
    n = len(result)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if result[j] < result[min_idx]:
                min_idx = j
        result[i], result[min_idx] = result[min_idx], result[i]
    return result


def insertion_sort(arr):
    """
    Sort array using insertion sort algorithm.
    """
    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and key < result[j]:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def merge_sort(arr):
    """
    Sort array using merge sort algorithm.
    """
    # Base case
    if len(arr) <= 1:
        return arr.copy()  
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])
    sorted_result = []
    i = j = 0
    
    while i < len(left_half) and j < len(right_half):
        if left_half[i] <= right_half[j]:
            sorted_result.append(left_half[i])
            i += 1
        else:
            sorted_result.append(right_half[j])
            j += 1
            
    sorted_result.extend(left_half[i:])
    sorted_result.extend(right_half[j:])
    return sorted_result


# ============================================================================
# PART 2: STABILITY DEMONSTRATION
# ============================================================================


def demonstrate_stability():
    """
    Demonstrate which sorting algorithms are stable by sorting products by price.
    """
    products = [
        {"name": "Widget A", "price": 1999, "original_position": 0},
        {"name": "Gadget B", "price": 999, "original_position": 1},
        {"name": "Widget C", "price": 1999, "original_position": 2},
        {"name": "Tool D", "price": 999, "original_position": 3},
        {"name": "Widget E", "price": 1999, "original_position": 4},
    ]
    
    algorithms = {
        "bubble_sort": bubble_sort,
        "selection_sort": selection_sort, 
        "insertion_sort": insertion_sort,
        "merge_sort": merge_sort
    }
    
    results = {}
    
    for algo_name, sort_func in algorithms.items():
        prices = [p["price"] for p in products]
        sorted_prices = sort_func(prices)
        sorted_products = []
        prices_copy = [p["price"] for p in products]
        for price in sorted_prices:
            for i, original_price in enumerate(prices_copy):
                if original_price == price:
                    sorted_products.append(products[i])
                    prices_copy[i] = None
                    break
                    
        pos_999 = [p["original_position"] for p in sorted_products if p["price"] == 999]
        pos_1999 = [p["original_position"] for p in sorted_products if p["price"] == 1999]
        is_stable = (pos_999 == [1, 3]) and (pos_1999 == [0, 2, 4])
        results[algo_name] = "Stable" if is_stable else "Unstable"
    return results


# ============================================================================
# PART 3: PERFORMANCE BENCHMARKING
# ============================================================================

def load_dataset(filename):
    """Load a dataset from JSON file."""
    with open(f"datasets/{filename}", "r") as f:
        return json.load(f)

def load_test_cases():
    """Load test cases for validation."""
    with open("datasets/test_cases.json", "r") as f:
        return json.load(f)

def test_sorting_correctness():
    """Test that sorting functions work correctly on small test cases."""
    print("="*70)
    print("TESTING SORTING CORRECTNESS")
    print("="*70 + "\n")
    
    test_cases = load_test_cases()
    
    test_names = ["small_random", "small_sorted", "small_reverse", "small_duplicates"]
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }
    
    for test_name in test_names:
        print(f"Test: {test_name}")
        print(f"  Input:    {test_cases[test_name]}")
        print(f"  Expected: {test_cases['expected_sorted'][test_name]}")
        print()
        
        for algo_name, algo_func in algorithms.items():
            try:
                result = algo_func(test_cases[test_name].copy())
                expected = test_cases['expected_sorted'][test_name]
                status = "✓ PASS" if result == expected else "✗ FAIL"
                print(f"    {algo_name:20s}: {result} {status}")
            except Exception as e:
                print(f"    {algo_name:20s}: ERROR - {str(e)}")
        
        print()

def benchmark_algorithm(sort_func, data):
    """
    Benchmark a sorting algorithm on given data.
    """
    data_copy = data.copy()
    tracemalloc.start()
    start_time = time.perf_counter()
    sort_func(data_copy)
    end_time = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    execution_time_ms = (end_time - start_time) * 1000
    peak_memory_kb = peak / 1024
    return execution_time_ms, peak_memory_kb

def benchmark_all_datasets():
    """Benchmark all sorting algorithms on all datasets."""
    print("\n" + "="*70)
    print("BENCHMARKING SORTING ALGORITHMS")
    print("="*70 + "\n")
    
    datasets = {
        "orders.json": ("Order Processing Queue", 50000, 5000),
        "products.json": ("Product Catalog", 100000, 5000),
        "inventory.json": ("Inventory Reconciliation", 25000, 5000),
        "activity_log.json": ("Customer Activity Log", 75000, 5000)
    }
    
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }
    
    for filename, (description, full_size, sample_size) in datasets.items():
        print(f"Dataset: {description} ({sample_size:,} element sample)")
        print("-" * 70)
        
        try:
            data = load_dataset(filename)
            data_sample = data[:sample_size]
            for algo_name, algo_func in algorithms.items():
                try:
                    exec_time, memory = benchmark_algorithm(algo_func, data_sample)
                    print(f"  {algo_name:20s}: {exec_time:8.2f} ms | {memory:8.2f} KB")
                except Exception as e:
                    print(f"  {algo_name:20s}: ERROR - {str(e)}")
            print()
        except FileNotFoundError:
             print(f"  [!] Missing file: {filename}. Make sure to run data_generator.py first!\n")

def analyze_stability():
    """Test and display which algorithms are stable."""
    print("="*70)
    print("STABILITY ANALYSIS")
    print("="*70 + "\n")
    print("Testing which algorithms preserve order of equal elements...\n")
    results = demonstrate_stability()
    for algo_name, stability in results.items():
        print(f"  {algo_name:20s}: {stability}")
    print()

if __name__ == "__main__":
    print("SORTING ASSIGNMENT - STARTER CODE")
    print("Implement the sorting functions above, then run tests.\n")
    test_sorting_correctness()
    benchmark_all_datasets()
    analyze_stability()