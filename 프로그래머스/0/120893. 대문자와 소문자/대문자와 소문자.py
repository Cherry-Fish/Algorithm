def solution(my_string):
         #sum()함수와 달리 값들을 하나로 합치는게 아니라 제너레이터 표현은 옳지 않다.
         #''.join()은 문자열을 결합할 때 쓰는 방법 중 하나이다. 리스트나 튜플같은 이터러블 객체에 포함된 문자열 요소를 결합함
         #''은 문자열의 사이에 들어갈 것을 넣는 자리이다.
         #이미 swapcase()함수는 문자열로 반환되기 때문에 제네레이터를 굳이 쓸 필요가 없다.
         #return my_string.swapcase() <- 이게 맞다.
        return my_string.swapcase()