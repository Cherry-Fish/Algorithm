def solution(n):
    answer = []
    array = [i for i in range(1, n+1)]
    return [i for i in array if i%2 != 0]
#다른 사람의 풀이
#return [i for i in range(1, n+1, 2)] 반복문 활용