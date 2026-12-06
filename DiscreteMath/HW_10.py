import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo


@app.cell
def _():
    def problem_1():
        arr = list(map(int, input().split()))
        n_ops = 0


        for i in range(len(arr)-1):
            swapped = False
    
            for j in range(len(arr)-1):
                if arr[j] > arr[j+1]:
                    arr[j],arr[j+1] = arr[j+1], arr[j]
                    swapped = True

            if swapped:
                n_ops += 1

        print(n_ops)

    problem_1()


@app.cell
def _():
    def problem_2():
        arr = list(map(int, input().split()))
        n_ops = 0
        for i in range(1, len(arr)):
            j = i
            while j > 0 and arr[j-1] > arr[j]:
                arr[j], arr[j-1] = arr[j-1], arr[j]
                n_ops += 1
                j -= 1
        print(n_ops)

    problem_2()


@app.cell
def _():
    def problem_3():
        arr = list(map(int, input().split()))
        n_ops = 0
    
        for i in range(len(arr)-1):
            k = i
            for j in range(i+1,len(arr)):
                if arr[j] < arr[k]:
                    k = j
            arr[i], arr[k] = arr[k], arr[i]
            n_ops += k-i

        print(n_ops)

    problem_3()


@app.cell
def _():
    def problem_4():
        arr = list(map(int, input().split()))
        n_ops = 0
        for i in range(1, len(arr)):
            j = i
            while j > 0 and arr[j-1] > arr[j]:
                arr[j], arr[j-1] = arr[j-1], arr[j]
                n_ops += 1
                j -= 1
            
        print(n_ops)

    problem_4()


if __name__ == "__main__":
    app.run()
