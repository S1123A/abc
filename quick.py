    def quick(arr,low,high):
    if low<high:
        pivot = partition(arr,low,high)
        quick(arr,low,pivot-1)
        quick(arr,pivot+1,low)
        
def partition(arr,low,high):
    p = arr[low]
    i = low+1
    j = high
    
    while True:
        while i <= j and arr[i] <= p:
            i += 1
        while i <= j and arr[j] >= p:
            j -= 1
        if i<=j:
            arr[i],arr[j] = arr[j],arr[i]
        else:
            break
        
    arr[low],arr[j] = arr[j],arr[low]
    return j

arr = [9,4,23,10,2,1,3,2]
quick(arr,0,len(arr)-1)
print("sorted array:",arr)