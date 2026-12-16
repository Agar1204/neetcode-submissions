class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        if len(pairs) <= 1:
            return pairs
        pivot = pairs[-1]
        l = 0
        for i in range(len(pairs)):
            if pairs[i].key < pivot.key:
                temp = pairs[i]
                pairs[i] = pairs[l]
                pairs[l] = temp
                l += 1
        pairs[-1] = pairs[l]
        pairs[l] = pivot
        left = self.quickSort(pairs[:l])
        right = self.quickSort(pairs[l+1:])
        return left + [pairs[l]] + right
        