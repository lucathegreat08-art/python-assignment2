def solution(A):
    #I want the length of the set of numbers(duplicates removed) of all the absolute values
    #in the list
    #I take the absolute value of every index in the list and then sort out duplicates
    return len(set(abs(x) for x in A))
