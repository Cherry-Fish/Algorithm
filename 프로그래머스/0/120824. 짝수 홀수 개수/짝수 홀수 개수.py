def solution(num_list):
    answer = [0,0]
    for i in num_list:
        if i % 2 == 0:
        #answer[n%2]+=1 이런 센스가 있다면
            answer[0] += 1
        else:
            answer[1] += 1
    return answer

num_list = [1, 2, 3, 4, 5]
print(solution(num_list))