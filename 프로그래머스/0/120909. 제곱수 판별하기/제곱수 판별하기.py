def solution(n):
    for i in range(1000002):
        l = i * i
        if l == n:
            return 1
        elif i == 1000001:
            return 2