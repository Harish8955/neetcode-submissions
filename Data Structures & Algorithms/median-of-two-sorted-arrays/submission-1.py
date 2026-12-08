class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a=nums1+nums2
        l=sorted(a)

        left=0
        right=len(l)-1
        mid=(left+right)//2
        if len(l)%2==0:
           return ((l[mid]+l[mid+1])/2)
        
        else:
            return(l[mid])
            


        