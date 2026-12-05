def solution(A):
    #First we sort in ascending order
    A.sort()
    #We take the length of the list
    N = len(A)
    
    #We want to look at three values in the list but we dont want to go over
    #the length so we search the range N - 2

    for i in range(N-2):
        #Now we check if the sum of the first two values is greater than the third value
        #If this is the case we know we can make a triangle from the inequalities given, and we return 1
        if A[i] + A[i + 1] > A[i + 2]:
            return 1
    
    #If we can't find values that work, we return 0
    return 0


