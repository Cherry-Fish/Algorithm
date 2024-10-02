def solution(n):
    return sum(int(i) for i in str(n))
    """"정석
    while n:
        answer += n%10
        n //= 10
    """