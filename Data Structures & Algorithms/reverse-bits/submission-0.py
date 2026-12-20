class Solution:
    def reverseBits(self, n: int) -> int:
        solution = 0
        for i in range(0, 32):
            print(f"{i=},{n=},{solution=}, solution*2={(solution<<1) + n&1}")
            solution = (solution<<1) + (n&1)
            print(f"{i=},{n=},{solution=}, solution*2={solution << 1}")
            n = n >> 1
        return solution 