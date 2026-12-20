class Solution:
    def hammingWeight(self, n: int) -> int:
        n_positive_bits = 0
        while n > 0:
            n_positive_bits += n&1
            n = n>> 1

        return n_positive_bits