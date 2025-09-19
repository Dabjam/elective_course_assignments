def sor(nums1, m, nums2, n):

    res = nums1[:m] + nums2
    
    for i in range(len(res)):
        nums1[i] = res[i]

    

# Тест 1
# nums1 = [1,2,3,0,0,0]
# m = 3
# nums2 = [2,5,6]
# n = 3
# sor(nums1, m, nums2, n)
# print(nums1)

# Тест 2

nums1 = [1]
m = 1
nums2 = []
n = 0
sor(nums1, m, nums2, n)
print(nums1)  
