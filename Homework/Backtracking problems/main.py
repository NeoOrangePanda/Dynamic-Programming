def count_paths(maze):
    n = len(maze)
    m = len(maze[0])

    dp = [[0]*m for _ in range(n)]

    if maze[0][0] == 0:
        dp[0][0] = 1

    for i in range(n):
        for j in range(m):
            if maze[i][j] == 1:
                dp[i][j] = 0
            else:
                if i > 0:
                    dp[i][j] += dp[i-1][j]
                if j > 0:
                    dp[i][j] += dp[i][j-1]

    return dp[n-1][m-1]

maze = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0]
]

print("Number of ways:", count_paths(maze))
