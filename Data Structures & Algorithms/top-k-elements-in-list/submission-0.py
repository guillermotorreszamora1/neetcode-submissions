from collections import defaultdict
from heapq import heapify_max, heappop_max
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)

        #Compute the frequencies
        for num in nums:
            freq[num] = freq[num] + 1;

        #Make them into a a list of tuples [(freq, num)....]
        frequencies_list = []
        for num in freq:
            frequencies_list.append((freq[num], num))

        heapify_max(frequencies_list)

        answer = []
        for i in range(k):
            _, num = heappop_max(frequencies_list)
            answer.append(num)

        return answer
        