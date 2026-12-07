import marimo

__generated_with = "0.25.0"
app = marimo.App(width="medium")


@app.cell
def _():
    def rescale(arr, a, b):
        a = float(a)
        b = float(b)

        def find_min_max(arr):
            x0 = float('inf')
            x1 = float('-inf')

            for i in range(len(arr)):
                for j in range(len(arr[0])):
                    n = arr[i][j]
                    if n > x1:
                        x1 = n

                    if n < x0:
                        x0 = n

            return(x0,x1)


        x0,x1 = find_min_max(arr)

        answer = []
        for row in arr:
            rescaled_row = [
                round(a + ((b - a) * (val - x0) / (x1 - x0)), 3)
                for val in row
            ]
            answer.append(rescaled_row)
        


        return(answer)

    
    l = [[1,2,3],[4,533,6],[7,8,35333]]
    rescale(l, 1 ,81)
    return


@app.cell
def _():
    def zscale(arr, axis=0):
        axis = int(axis)
        res = [row[:] for row in arr]

        def sd_mean(sub_arr):
            mean_arr = sum(sub_arr) / len(sub_arr)
            variance = sum((i - mean_arr) ** 2 for i in sub_arr) / (len(sub_arr) - 1)
            sd = variance ** 0.5
            return sd, mean_arr

        if axis == 1:
            for i in range(len(res)):
                sd, mean_arr = sd_mean(res[i])
                for j in range(len(res[i])):
                    res[i][j] = round((res[i][j] - mean_arr) / sd, 3)

        elif axis == 0:
            for i in range(len(res[0])):
                col = [row[i] for row in res]
                sd, mean_arr = sd_mean(col)
                for j in range(len(res)):
                    res[j][i] = round((res[j][i] - mean_arr) / sd, 3)

        return res

    li = [[1,2,3],[4,533,6],[7,8,35333]]

    zscale(li,0)
    return (li,)


@app.cell
def _(li):
    import math
    def log2fc(arr, aindxs, bindxs):

        answers = []
        for i in range(len(arr)):

            group_a = []
            group_b = []

            for j in range(len(arr[i])):
                if j in aindxs:
                    group_a.append(arr[i][j])
                elif j in bindxs:
                    group_b.append(arr[i][j])

            ma = sum(group_a)/len(group_a)
            mb = sum(group_b)/len(group_b)

            l2fc = math.log2(ma/mb)
            answers.append(round(l2fc,3))


        return(answers)
    log2fc(li, [1,2],[0])

    return


@app.cell
def _():
    def problem_7():
        import regex as re
        arr = input().split()
        answers = []

        for i in arr:
            m = re.findall(r'\d+',i)
            answers.append(m[0])

        print(*answers)

    problem_7()


    return


@app.cell
def _():
    import re


    def extract_hashtags_mentions(text):
        return {
            "mentions": re.findall(r"(?<!\w)@\w+", text),
            "hashtags": re.findall(r"(?<!\w)#\w+", text),
        }

    return


@app.cell
def _():
    def welch(arr, aindxs, bindxs):




        def sd_mean(sub_arr):
            mean_arr = sum(sub_arr) / len(sub_arr)
    
            variance = sum((i - mean_arr) ** 2 for i in sub_arr) / (len(sub_arr) - 1)
            sd = variance ** 0.5
            return sd, mean_arr



        def welch_single(row, aindxs, bindxs):
            group_a = []
            group_b = []

            for i in range(len(row)):
                if i in aindxs:
                    group_a.append(row[i])
                else:
                    group_b.append(row[i])
            sd_a, mean_a = sd_mean(group_a)
            sd_b, mean_b = sd_mean(group_b)

            upper = mean_a - mean_b
            lower = ((sd_a**2 / len(group_a)) + (sd_b**2 / len(group_b)))**0.5

            t = upper/lower

            return(t)


        answers = []

        for i in arr:
            answers.append(welch_single(i, aindxs, bindxs))

        return(answers)
        
    a = [[1,2,3,5], [8,0,8,5], [5,5,5,4]]
    welch(a, [0,1], [2])
        

    
    return


@app.cell
def _():
    import re

    def rearrange_dates(text):

        pattern = r"\b(\d{2})-(\d{2})-(\d{4})\b"
    
        text_i = re.sub(pattern, r"\3-\2-\1", text)
        return(text_i)


    print(rearrange_dates('22-22-2022'))
    
    return


@app.cell
def _():
    import re


    def extract_emails(text):
      pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
      return re.findall(pattern, text)
    


    return


@app.function
def determinant(M):
    if len(M) == 1:
        return M[0][0]
    if len(M) == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]

    cofactor_row = M[0]
    matrix_row = M[1:]
    det = 0

    for coef_idx in range(len(cofactor_row)):
        small_matrix = [[] for _ in range(len(M) - 1)]
        
        for row in range(len(matrix_row)):
            for k in range(len(matrix_row[row])):
                if k != coef_idx:
                    small_matrix[row].append(matrix_row[row][k])

        sign = (-1) ** coef_idx
        det += sign * cofactor_row[coef_idx] * determinant(small_matrix)

    return det


if __name__ == "__main__":
    app.run()
