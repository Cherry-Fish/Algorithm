def solution(money):
    cups = []
    cups.append(money//5500)
    cups.append(money%5500)
    return cups