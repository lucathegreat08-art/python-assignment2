def solution(A):
    #First we sort in ascending order
    A.sort()
    #We take the length of the list
    N = len(A)
    count = 0
    
    #We start at index 2 because a triangle requires
    #three sides, and k represents the largest side

    for k in range(2,N):
        i = 0
        j = k - 1
        while i < j:
            if A[i] + A[j] > A[k]:
                count += j - i
                j -= 1
            else:
                i += 1
    #If we can't find values that work, we return 0
    return count
print(solution([10,2,5,1,8,12]))
