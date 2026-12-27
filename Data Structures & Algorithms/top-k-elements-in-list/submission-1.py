class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        mp = {}

        for n in nums:
            mp[n] = mp.get(n, 0) + 1

        bucket = [[] for i in range(len(nums) + 1)]

        for n, freq in mp.items():
            bucket[freq].append(n)

        ans = []

        for i in range(len(bucket) - 1, 0, -1):

            for n in bucket[i]:
                ans.append(n)

                if len(ans) == k:
                    return ans