# 120803. 두 수의 차 구하기

정수 `num1`에서 `num2`를 뺀 값을 반환한다. 두 정수의 범위는 각각 -50,000부터 50,000까지다. [문제 원문](https://school.programmers.co.kr/learn/courses/30/lessons/120803)

## 예시

| num1 | num2 | 결과 |
| :---: | :---: | :---: |
| 2 | 3 | -1 |
| 100 | 2 | 98 |

## 뺄셈 연산

Python의 `-` 연산자는 왼쪽 수에서 오른쪽 수를 뺀다. 순서에 따라 결과가 달라지므로 `num1 - num2`로 계산한다. 예를 들어 `2 - 3`은 `-1`이다.

## 풀이

`num1 - num2`를 계산하고 `return`으로 결과를 반환한다.

```python
def solution(num1, num2):
    return num1 - num2
```

주어진 정수 범위에서 시간 복잡도와 추가 공간 복잡도는 모두 O(1)이다.

[Python 풀이 보기](solution.py)
