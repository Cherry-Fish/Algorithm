def solution(my_string):
    #sum을 쓰기 위해 문자열인 i를 정수형으로 바꿔야 하기 때문에 int(i)를 사용한다.
    #isdigit()매서드를 사용해 i가 참이면 그 값을 반환하는 매서드이다.
    return sum(int(i) for i in my_string if i.isdigit())
    

#자료형 변환에 신경 쓸것.
#isdigit()매서드의 존재.
