import sys
def problem_3():
    lines = sys.stdin.read().strip().splitlines()
    matrix = [list(map(float, line.split())) for line in lines if line.strip()]
    dp = [[0 for i in range(len(matrix[0])+1)] for j in range(len(matrix)+1)]




    dp[0] = [float('inf') for i in range(len(dp[0]))]
    dp[1][1] = matrix[0][0]

    for i in range(len(dp)):
        dp[i][0] = float('inf')

    for i in range(1, len(dp)):
        for j in range(1, len(dp[i])):

            if i == 1 and j == 1:
                continue


            dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + matrix[i-1][j-1]

    print(int(dp[-1][-1]))

if __name__ == '__main__':
    problem_3()
