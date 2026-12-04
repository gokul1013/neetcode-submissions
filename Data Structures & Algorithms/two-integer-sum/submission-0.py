class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        positions = {}
        for i in range(len(nums)):
            positions[nums[i]] = i

        # Step 2: for each number, look up its partner
        for i in range(len(nums)):
            partner = target - nums[i]
            if partner in positions and positions[partner] != i:
                return [i, positions[partner]]

        return []