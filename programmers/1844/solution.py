from collections import deque

dx = [-1, 0, 1, 0]
dy = [0, -1, 0, 1]


def bfs(maps, visited):
    queue = deque()
    queue.append((0, 0))
    visited[0][0] = 1

    while queue:
        x, y = queue.popleft()

        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]

            if nx < 0 or ny < 0 or nx >= len(maps) or ny >= len(maps[0]):
                continue
            if visited[nx][ny] == 0 and maps[nx][ny] == 1:
                visited[nx][ny] = visited[x][y] + 1
                queue.append((nx, ny))


def solution(maps):
    n, m = len(maps), len(maps[0])
    visited = [[0 for i in range(m)] for j in range(n)]
    bfs(maps, visited)
    if visited[n - 1][m - 1] != 0:
        return visited[n - 1][m - 1]
    return -1
