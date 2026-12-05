def solution(A):
    #Sort the list from least to greatest
    A.sort()
    #What I want is the maximum possible value
    #This could either come from the top three values in the list
    #or the lowest two which make a positive number if negative
    #times the highest number.
    #I take the maximum of these two values
    return max(A[-3]*A[-2]*A[-1], A[0]*A[1]*A[-1])




    