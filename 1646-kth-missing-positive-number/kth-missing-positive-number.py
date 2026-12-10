class Solution(object):
    def findKthPositive(self, arr, k):
        """
        :type arr: List[int]
        :type k: int
        :rtype: int
        """
        l = []
        for i in range(1, max(arr)+k+1):
            if i not in arr:
                l.append(i)
        return l[k-1]
        