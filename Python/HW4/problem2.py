import sys, os

def solve():
    mat = sys.stdin.read().strip()
    rowmeans = []
    colmeans = []

    mat = mat.split('\n')
    for i in range(len(mat)):
        row = mat[i].split()
        mat[i] = list(map(float, row))
        rowmeans.append(sum(mat[i])/len(mat[i]))

    nrows = len(mat)
    ncols = len(mat[0])

    for col in range(ncols):
        col_i = []

        for row in range(nrows):
            col_i.append(mat[row][col])

        colmeans.append(sum(col_i)/len(col_i))


    print(" ".join(f"{x:.3f}" for x in rowmeans))
    print(" ".join(f"{x:.3f}" for x in colmeans))




    



if __name__ == '__main__':
    solve()
