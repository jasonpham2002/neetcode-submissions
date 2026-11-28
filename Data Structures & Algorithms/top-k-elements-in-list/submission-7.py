class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        val_freq = defaultdict(int)
        #freq_val = defaultdict(int)
        for i in nums:
            val_freq[i]+=1
        ranked = dict(sorted(val_freq.items(),key=lambda item: item[1], reverse=True))
        result = []
        count = 0
        for i in ranked:
            count+=1
            result.append(i)
            if count == k:
                break
        return result
            