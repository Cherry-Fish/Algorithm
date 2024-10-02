def solution(box, n):
    """if box[0] >= n and box[1] >= n and box[2] >= n:
        return (box[0] // n) * (box[1] // n) * (box[2] // n)
    else:
        return 0"""
    return (box[0] // n) * (box[1] // n) * (box[2] // n)
    