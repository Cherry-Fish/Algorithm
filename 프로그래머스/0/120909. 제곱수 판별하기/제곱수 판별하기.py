def solution(n):
    for i in range(1000002):
        l = i * i
        if l == n:
            return 1
        elif i == 1000001:
            return 2
#다른 사람의 풀이        
#def solution(n):
#   return 1 if (n ** 0.5).is_integer() else 2
