import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return


@app.cell
def _():
    def problem_1():
        def solve(m):
            dist = [list(map(int, row.split())) for row in m]
            n = len(dist)
            memo = {}

            def dp(visited, u):
                if sum(visited) == n:
                    return 0, [u + 1]
                if (visited, u) in memo:
                    return memo[(visited, u)]

                best = (float('inf'), [])
                for v in range(n):
                    if not visited[v]:
                        next_visited = visited[:v] + (1,) + visited[v + 1:]
                        cost, path = dp(next_visited, v)
                        best = min(best, (dist[u][v] + cost, [u + 1] + path))

                memo[(visited, u)] = best
                return best

            min_dist, best_path = min(
                dp(tuple(1 if j == i else 0 for j in range(n)), i)
                for i in range(n)
            )
            return min_dist, best_path

        n = int(input())
        m = [input() for _ in range(n)]

        x,y = solve(m)

        print(x)
        print(*y)


    problem_1()
    return


@app.cell
def _():
    def problem_2():
        def solve(s):
            a = 0
            ab = 0
            abc = 0
            for ch in s:
                if ch == 'a':
                    a += 1
                elif ch == 'b':
                    ab += a
                elif ch == 'c':
                    abc += ab
            return abc

        s = input().strip()
        print(solve(s))


    problem_2()
    return


@app.cell
def _():
    def problem_3():
        def solve(n):
            MOD = 10**9
            moves = {
                0: (4, 6),
                1: (6, 8),
                2: (7, 9),
                3: (4, 8),
                4: (0, 3, 9),
                5: (),
                6: (0, 1, 7),
                7: (2, 6),
                8: (1, 3),
                9: (2, 4)
            }
        
            dp = [1] * 10
            dp[0] = 0
            dp[8] = 0
        
            for _ in range(n - 1):
                next_dp = [0] * 10
                for d in range(10):
                    for nxt in moves[d]:
                        next_dp[nxt] = (next_dp[nxt] + dp[d]) % MOD
                dp = next_dp
            
            return sum(dp) % MOD

        n = int(input())
        print(solve(n))

    problem_3()
    return


@app.cell
def _():
    def problem_4():
        def solve(n):
            dp = [0] * (n + 1)
            parent = [0] * (n + 1)
        
            for i in range(2, n + 1):
                dp[i] = dp[i - 1] + 1
                parent[i] = i - 1
            
                if i % 2 == 0 and dp[i // 2] + 1 < dp[i]:
                    dp[i] = dp[i // 2] + 1
                    parent[i] = i // 2
                
                if i % 3 == 0 and dp[i // 3] + 1 < dp[i]:
                    dp[i] = dp[i // 3] + 1
                    parent[i] = i // 3
                
            path = []
            curr = n
            while curr != 0:
                path.append(curr)
                curr = parent[curr]
            
            path.reverse()
            return dp[n], path

        n = int(input())
        ans, s = solve(n)
        print(ans)
        print(*s)

    problem_4()


    return


if __name__ == "__main__":
    app.run()
