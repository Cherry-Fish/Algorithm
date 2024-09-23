def solution(n):
    #피자는 7조각
    #if 20명, 20/7= 2.8
    #1보다 작으면 1판 필요, 3보다 작으면 2판 필요
    a = n / 7  # 2.8
    b = n // 7 # 2
    if a == b:
        return b
    elif a != b:
        return b+1
#다른 풀이
#def solution(n):
#    return (n - 1) // 7 + 1 그냥 수학못하는 나..