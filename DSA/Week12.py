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
        G = dict()
        n = int(input())
        for i in range(n):
            if i not in G:
                G[i] = []

            row = list(map(int, input().split()))

            for a in range(len(row)):
                if row[a] == 1:
                    G[i].append(a)



    
        def DFS(G, start, visited):
            n_edges = len(G[start])
            visited.add(start)

        
            for i in G[start]:
                if i not in visited:
                    n_edges += DFS(G, i, visited)

            return(n_edges)
                


        print((DFS(G,0,set()))//2)

    problem_1()
    return


@app.cell
def _():
    def problem_2():
        G = dict()
        n = int(input())
        for i in range(n):
            if i not in G:
                G[i] = []

            row = list(map(int, input().split()))

            for a in range(len(row)):
                if row[a] == 1:
                    G[i].append(a)



    
        def DFS(G, start, visited):
            n_edges = len(G[start])
            visited.add(start)

        
            for i in G[start]:
                if i not in visited:
                    n_edges += DFS(G, i, visited)

            return(n_edges)

        print(G)


    problem_2()
    
    return


if __name__ == "__main__":
    app.run()
