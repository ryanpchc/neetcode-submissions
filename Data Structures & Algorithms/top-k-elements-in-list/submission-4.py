class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create freq map of nums
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # create n + 1 buckets
        buckets = [[] for i in range(len(nums) + 1)]
        for num, ct in freq.items():
            buckets[ct].append(num)

        # return top k freq elements
        top_k = []
        for i in range(len(nums), -1, -1):
            for num in buckets[i]:
                top_k.append(num)

                if len(top_k) == k:
                    return top_k