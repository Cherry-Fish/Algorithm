def solution(dot):
    if dot[0] > 0 and dot[1] > 0:
        return 1
    elif dot[0] > 0 and dot[1] < 0:
        return 4
    elif dot[0] < 0 and dot[1] < 0:
        return 3
    elif dot[0] < 0 and dot[1] > 0:
        return 2

def solution1(dot):
    quad = [(3,2),(4,1)]
    return quad[dot[0] > 0][dot[1] > 0]

dot = [-7, 9]
print(solution(dot))