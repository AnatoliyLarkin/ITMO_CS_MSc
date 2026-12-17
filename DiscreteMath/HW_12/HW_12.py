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
        arr = list(map(int,input().split()))

        dp = [1] * len(arr)

        for i in range(1, len(arr)):
            for j in range(0,i):
                if arr[i] > arr[j] and dp[j]+1 > dp[i]:
                    dp[i] = dp[j] + 1

        print(max(dp))

    problem_1()

    
    return


@app.cell
def _():
    def problem_2():
        arr = list(map(int,input().split()))

        dp = [1] * len(arr)
        parent = [-1] * len(arr)

        for i in range(1, len(arr)):
            for j in range(0,i):
                if arr[i] > arr[j] and dp[j]+1 > dp[i]:
                    dp[i] = dp[j] + 1
                    parent[i] = j



        curr = dp.index(max(dp))

        seq = []
        while curr != -1:
            seq.append(curr+1)
            curr = parent[curr]

        print(*seq[::-1])

    problem_2()    
    return


@app.cell
def _():


    return


if __name__ == "__main__":
    app.run()
