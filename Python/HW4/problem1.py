import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import sys,os

    def solve():

        inp = sys.stdin.read()
        inp = inp.split('\n')
        a,b,m = round(float(inp[0]),3),round(float(inp[1]),3), inp[2:]
        m_new = []
        for row in m:
            row = list(map(float, row.split()))

            for j in range(len(row)):
                if row[j] < a:
                    row[j] = a
                elif row[j] > b:
                    row[j] = b
                else:
                    row[j] = round(row[j],3)


            m_new.append(row)


        for i in m_new:
            print(*(f"{x:6}" for x in i))


    if __name__ == '__main__':
        solve()


if __name__ == "__main__":
    app.run()
