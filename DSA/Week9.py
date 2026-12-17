import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return


@app.cell
def _():
    def problem_1():
        answers = []
        t = int(input())

        def solve(a,b,c):
    
            lower = max(0, a-b-c, b-a-c, c-a-b)
            upper = a+b+c

            for d in range(lower+1, upper):
                return(d)

        for _ in range(t):
            arr = list(map(int, input().split()))

            a,b,c = arr[0], arr[1], arr[2]

            answers.append(solve(a,b,c))


        for i in answers:
            print(i)




    problem_1()
    
    


    return


@app.cell
def _():
    return


@app.cell
def _():
    def problem_3():
        s = int(input().split()[0])
        w = list(map(int, input().split()))

        dp = [0] * (s + 1)

        for weight in w:
            for i in range(s, weight - 1, -1):
                if dp[i - weight] + weight > dp[i]:
                    dp[i] = dp[i - weight] + weight
            
        print(dp[-1])

    problem_3()
    return


@app.cell
def _():
    def problem_2():
        t = int(input())
        for _ in range(t):
            n, T = map(int, input().split())
            a = list(map(int, input().split()))
            ans = []
            half = 0
            for x in a:
                if x * 2 < T:
                    ans.append(0)
                elif x * 2 > T:
                    ans.append(1)
                else:
                    ans.append(half)
                    half ^= 1
            print(*ans)

    problem_2()
    return


@app.cell
def _():
    def problem_4():
        n, M = map(int, input().split())
    
        m = list(map(int, input().split()))


        c = list(map(int, input().split()))
    
        dp = [[0] * (M + 1) for _ in range(n + 1)]
        for i in range(1, n + 1):
            w_i = m[i - 1]
        
            v_i = c[i - 1]
        
            for w in range(M + 1):
            
                dp[i][w] = dp[i - 1][w]
                if w >= w_i and dp[i - 1][w - w_i] + v_i > dp[i][w]:
                    dp[i][w] = dp[i - 1][w - w_i] + v_i
        ans = []
        w = M
    
        for i in range(n, 0, -1):
        
            if dp[i][w] != dp[i - 1][w]:
                ans.append(i)
            
                w -= m[i - 1]
        ans.reverse()
        print(len(ans))
        print(*ans)

    problem_4()
    return


if __name__ == "__main__":
    app.run()
