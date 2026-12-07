import sys

def solve():
    data = sys.stdin.read().strip().split('\n')

    a,b,m = float(data[0]), float(data[1]), data[2:]
    m_formatted = []

    for row in m:
        row_i = []
        row = list(map(float, row.split()))
        for i in row:

            if i < a:
                row_i.append(round(a,3))

            elif i > b:
                row_i.append(round(b,3))

            else:
                row_i.append(round(i,3))

        m_formatted.append(row_i)


    


    for i in m_formatted:
        print(" ".join(f"{x:>6.3f}" for x in i))

    




if __name__ == "__main__":
    solve()
