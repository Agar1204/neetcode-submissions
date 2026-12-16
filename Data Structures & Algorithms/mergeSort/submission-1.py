class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        if len(pairs) <= 1:
            return pairs
        m = len(pairs) // 2
        left = self.mergeSort(pairs[:m])
        right = self.mergeSort(pairs[m:])
        return self.merge(left, right)

    def merge(self, left: List[Pair], right: List[Pair]) -> List[Pair]:
        l = r = 0
        output = []
        while l < len(left) and r < len(right):
            if left[l].key <= right[r].key:
                output.append(left[l])
                l+=1
            else:
                output.append(right[r])
                r+=1
        return output + left[l:] + right[r:]
        
