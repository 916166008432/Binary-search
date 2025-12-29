def binarysearch(nums,target):
    n=len(nums)
    idx=-1
    low,high=0,n-1
    while low<=high:
        mid=(low+high)//2
        if nums[mid]==target:
            idx=mid
            high=mid-1
        elif nums[mid]<target:
            low=mid+1
        else:
            high=mid-1
    return idx
target=4
nums=list(map(int,input().split()))
print(binarysearch(nums,target))
        