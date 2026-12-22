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
        G = []
        n = int(input())
        for i in range(n):
            row = list(map(int, input().split()))
            G.append(row)



        def solve(G):


            for i in range(len(G)):
                for j in range(len(G[i])):
                    if i == j and G[i][j] == 1:
                        return('NO')
    
    
                    if G[i][j] != G[j][i]:
                        return('NO')
    
            return('YES')


        print(solve(G))
    problem_2()

    return


@app.cell
def _():
    def problem_3():
        G = []
        n = int(input())
        for i in range(n):
            row = list(map(int, input().split()))
            G.append(row)


        edge_count = {i + 1: {"n_incoming": 0, "n_outcoming": 0} for i in range(n)}
        for i in range(len(G)):
            for j in range(len(G[i])):

                edge_count[i+1]['n_outcoming'] += G[i][j]
                edge_count[j+1]['n_incoming'] += G[i][j]


        sources = []
        sinks = []


        for N in edge_count:
            if edge_count[N]['n_outcoming'] == 0:
                sinks.append(N)

            if edge_count[N]['n_incoming'] == 0:
                sources.append(N)

        print(len(sources), *sources)
        print(len(sinks), *sinks)
    


    problem_3()
    return


@app.cell
def _():
    def problem_4():
        G = dict()
        n = int(input())
        ones_count = 0
    
        for i in range(n):
            G[i] = []
            row = list(map(int, input().split()))
            for a in range(len(row)):
                if row[a] == 1:
                    G[i].append(a)
                    ones_count += 1


                
        if ones_count != 2 * (n - 1):
            print('NO')
            return



        def DFS(G, start, visited):
            visited.add(start)
            for i in G[start]:
                if i not in visited:
                    DFS(G, i, visited)

            return(visited)


        pivot = 0

        traverse = DFS(G, pivot, set())

        if len(traverse) != len(G.keys()):
            print('NO')
        else:
            print('YES')

        
    problem_4()
    return


@app.cell
def _():
    def problem_5():
        import sys
        sys.setrecursionlimit(10**3)
        x = list(map(int, input().split()))
        n,m = x[0], x[1]
        G = {i:[] for i in range(n)}

        for i in range(m):
            x = list(map(int, input().split()))
            b,e = x[0]-1, x[1]-1
            G[b].append(e)
            G[e].append(b)


        n_components = 0
        visited_marking_global = {i:0 for i in range(n)}
        mapping = [0] * n

        def DFS(G, start, visited):
            visited.add(start)
            for i in G[start]:
                if i not in visited:
                    DFS(G, i, visited)

            return(visited)

    
        for i in range(n):
            if visited_marking_global[i] == 0:

                subgraph = DFS(G,i,set())
                n_components += 1

                for node in list(subgraph):
                    visited_marking_global[node] = 1
                    mapping[node] = n_components


        print(n_components)
        print(*mapping)

    problem_5()
            
            
            

    
    
    return


if __name__ == "__main__":
    app.run()
