def solution(n, times):
    start = 1
    end = max(times) * n
    answer = 0
    while end >= start:
        middle = (start + end) // 2

        people = 0
        for i in times:
            people += (middle // i)

        if people >= n:
            answer = middle
            end = middle - 1
        else:
            start = middle + 1

    return answer
