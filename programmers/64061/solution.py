def solution(board, moves):
    basket = []
    answer = 0

    for move in moves:
        column = move - 1

        for row in range(len(board)):
            doll = board[row][column]
            if doll == 0:
                continue

            board[row][column] = 0

            if basket and basket[-1] == doll:
                basket.pop()
                answer += 2
            else:
                basket.append(doll)

            break

    return answer
