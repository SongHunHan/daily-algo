# 120802. 두 수의 합 구하기

정수 `num1`과 `num2`를 더한 값을 반환한다. 두 정수의 범위는 각각 -50,000부터 50,000까지다. [문제 원문](https://school.programmers.co.kr/learn/courses/30/lessons/120802)

## 예시

| num1 | num2 | 결과 |
| :---: | :---: | :---: |
| 2 | 3 | 5 |
| 100 | 2 | 102 |

## 덧셈 연산

Python의 `+` 연산자는 두 수를 더한다. 양수뿐 아니라 음수와 0도 같은 방식으로 계산할 수 있다.

## 풀이

`num1 + num2`를 계산하고 `return`으로 결과를 반환한다.

```python
def solution(num1, num2):
    return num1 + num2
```

주어진 정수 범위에서 시간 복잡도와 추가 공간 복잡도는 모두 O(1)이다.

[Python 풀이 보기](solution.py)
