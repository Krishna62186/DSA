class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        st = set()
        ans = []

        for i in range(len(nums1)):
            st.add(nums1[i])
        
        for i in range(len(nums2)):
            if nums2[i] in st:
                ans.append(nums2[i])
                st.remove(nums2[i])

        return ans