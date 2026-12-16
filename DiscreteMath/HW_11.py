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

        arr = list(map(int, input().split()))

        def merge(a,b):
            merged = []


            idx_a = 0
            idx_b = 0
            while idx_a < len(a) and idx_b < len(b):
        

                if a[idx_a] < b[idx_b]:
                    merged.append(a[idx_a])
                    idx_a += 1
                elif a[idx_a]>b[idx_b]:
                    merged.append(b[idx_b])
                    idx_b += 1

                else:
                    merged.append(a[idx_a])
                    merged.append(b[idx_b])
                    idx_a += 1
                    idx_b += 1

            if idx_a == len(a):
                merged.extend(b[idx_b:])

            elif idx_b == len(b):
                merged.extend(a[idx_a:])

            return(merged)


        def merge_sort(arr):

            if len(arr) < 2:
                return(arr)

            else: 
    
                mid = (len(arr) //2) 
                left, right = arr[:mid], arr[mid:]
                return(merge(merge_sort(left), merge_sort(right)))
    
    

        ans = merge_sort(arr)
        print(*ans)




    
    problem_1()
    return


@app.cell
def _():
    def problem_2():
        arr = list(map(int, input().split()))

        def merge(a, b):
            merged = []
            n_merges = 0
            idx_a = 0
            idx_b = 0

            while idx_a < len(a) and idx_b < len(b):
                if a[idx_a] <= b[idx_b]:
                    merged.append(a[idx_a])
                    idx_a += 1
                else:
                    merged.append(b[idx_b])
                    idx_b += 1
                    n_merges += len(a) - idx_a

            merged.extend(a[idx_a:])
            merged.extend(b[idx_b:])

            return merged, n_merges

        def merge_sort(arr):
            if len(arr) < 2:
                return arr, 0

            mid = len(arr) // 2
            left, inv_left = merge_sort(arr[:mid])
            right, inv_right = merge_sort(arr[mid:])
            merged, inv_split = merge(left, right)

            return merged, inv_left + inv_right + inv_split

        sorted_arr, total_inversions = merge_sort(arr)
        print(total_inversions)

    problem_2()
    return


@app.cell
def _():
    def problem_3():
        distances = list(map(int, input().split()))
        n = len(distances) + 1
    
        arr = list(range(1, n + 1))
    
        for i in range(n - 2, -1, -1):
            swap_idx = i + distances[i]
            arr[i], arr[swap_idx] = arr[swap_idx], arr[i]
        
        print(*arr)

    problem_3()
    return


@app.cell
def _():
    def problem_4():
        t = list(map(int, input().split()))
        n = len(t)
    
        ans = []
        for i in range(n - 1, -1, -1):
            val = i + 1
            pos = t[i]
            ans.insert(pos, val)
        
        print(*ans)

    problem_4()
    return


@app.cell
def _():
    def problem_5():
        n, k = map(int, input().split())
        arr = list(map(int, input().split()))

        start = 0
        end = n - 1
        steps = 0

        while start <= end:
            steps += 1
            mid = (start + end) // 2
        
            if arr[mid] > k:
                end = mid - 1
            elif arr[mid] < k:
                start = mid + 1
            else:
                break
            
        print(steps)

    problem_5()
    
    return


if __name__ == "__main__":
    app.run()
