def solution(numbers):
    answer = []
    for i in numbers:
        answer.append(i*2)
    return answer
#다른 사람 풀이.
#리스트 컴프리헨션은 반복을 돌리면서 리스트를 만들어낸다는 것을 기억할 것.
#return [num*2 for num in numbers]