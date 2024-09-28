def solution(array):
    max_vlaue = array[0]
    max_index = 0
    for i in range(1, len(array)):
        if max_vlaue < array[i]:
            max_vlaue = array[i]
            max_index = i
    return [max_vlaue, max_index]