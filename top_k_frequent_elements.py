from collections import Counter
import heapq


def top_k_frequent_bucket_sort(nums: list[int], k: int) -> list[int]:
    """
    Bucket sort approach — O(n) time, O(n) space.
    Buckets are indexed by frequency; since max frequency <= n,
    we create n+1 buckets and collect from the end.
    """
    count = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]

    for num, freq in count.items():
        buckets[freq].append(num)

    result = []
    for freq in range(len(buckets) - 1, 0, -1):
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result

    return result


def top_k_frequent_heap(nums: list[int], k: int) -> list[int]:
    """
    Min-heap approach — O(n log k) time, O(n) space.
    Maintains a heap of size k; the k-th most frequent element
    is always at the top for efficient pruning.
    """
    count = Counter(nums)
    return heapq.nlargest(k, count.keys(), key=count.get)


if __name__ == "__main__":
    test_cases = [
        ([1, 1, 1, 2, 2, 3], 2, {1, 2}),
        ([1], 1, {1}),
        ([1, 2], 2, {1, 2}),
        ([4, 1, -1, 2, -1, 2, 3], 2, {-1, 2}),
    ]

    for nums, k, expected in test_cases:
        bucket_result = set(top_k_frequent_bucket_sort(nums, k))
        heap_result = set(top_k_frequent_heap(nums, k))

        bucket_pass = bucket_result == expected
        heap_pass = heap_result == expected

        print(f"nums={nums}, k={k}")
        print(f"  bucket sort -> {bucket_result} {'PASS' if bucket_pass else 'FAIL'}")
        print(f"  heap        -> {heap_result} {'PASS' if heap_pass else 'FAIL'}")
        print()
