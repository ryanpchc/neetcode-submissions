class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create freq map of nums
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # return top k freq elements
        return sorted(freq, key=freq.get, reverse=True)[:k]