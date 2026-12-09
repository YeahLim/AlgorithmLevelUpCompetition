def solution(n):
    dx = [1, 0, -1]
    dy = [0, 1, -1]
    triangle = [[0] * length for length in range(1, n + 1)]

    num = 2
    target = n * (n + 1) // 2
    direction = 0
    triangle[0][0] = 1
    row, col = 0, 0

    while num <= target:
        nr, nc = row + dx[direction], col + dy[direction]

        if  nr < 0 or nc < 0 or nr >= len(triangle) or nc >= len(triangle[nr]) or triangle[nr][nc] != 0:
            direction = (direction + 1) % len(dx)
            nr, nc = row + dx[direction], col + dy[direction]

        triangle[nr][nc] = num
        row, col = nr, nc
        num += 1

    answer = []
    for line in triangle:
        for value in line:
            answer.append(value)

    return answer