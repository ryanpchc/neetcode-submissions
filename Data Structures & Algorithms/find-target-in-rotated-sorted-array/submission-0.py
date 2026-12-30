class Solution:
    def search(self, nums: list[int], target: int) -> int:
        low, high = 0, len(nums) - 1

        while low < high:
            mid = (low + high) // 2

            if nums[mid] < nums[high]:
                if target > nums[mid] and target <= nums[high]:
                    low = mid + 1
                else:
                    high = mid

            else:
                if nums[low] <= target and target <= nums[mid]:
                    high = mid
                else:
                    low = mid + 1

        if nums[low] != target:
            return -1
        return low
            
            