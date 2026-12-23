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
        x = list(map(int, input().split()))
        n, m = x[0], x[1]
        G = {i: [] for i in range(n)}

        for i in range(m):
            x = list(map(int, input().split()))
            b, e = x[0] - 1, x[1] - 1
            G[b].append(e)
            G[e].append(b)

        n_components = 0
        visited_marking_global = {i: 0 for i in range(n)}
        mapping = [0] * n

        def DFS(G, start, visited):
            stack = [start]
            visited.add(start)
        
            while stack:
                curr = stack.pop()
                for i in G[curr]:
                    if i not in visited:
                        visited.add(i)
                        stack.append(i)
                    
            return visited

        for i in range(n):
            if visited_marking_global[i] == 0:
                subgraph = DFS(G, i, set())
                n_components += 1
                for node in list(subgraph):
                    visited_marking_global[node] = 1
                    mapping[node] = n_components

        print(n_components)
        print(*mapping)

    problem_5()
        
        
        



    return


@app.cell
def _():
    def problem_6():
        x = list(map(int, input().split()))
        n, m = x[0], x[1]
        G = {i: [] for i in range(n)}

        for i in range(m):
            x = list(map(int, input().split()))
            b, e = x[0] - 1, x[1] - 1
            G[b].append(e)
            G[e].append(b)

        visited_marking_global = {i: 0 for i in range(n)}
        mapping = [0] * n
        is_bipartite = True

        def DFS(G, start, visited):
            stack = [start]
            visited[start] = 1
        
            while stack:
                curr = stack.pop()
                next_color = 2 if visited[curr] == 1 else 1
                for i in G[curr]:
                    if i not in visited:
                        visited[i] = next_color
                        stack.append(i)
                    elif visited[i] == visited[curr]:
                        return None
                    
            return visited

        for i in range(n):
            if visited_marking_global[i] == 0:
                subgraph = DFS(G, i, {})
                if subgraph is None:
                    is_bipartite = False
                    break
                for node, color in subgraph.items():
                    visited_marking_global[node] = 1
                    mapping[node] = color

        if is_bipartite:
            print("YES")
            print(*mapping)
        else:
            print("NO")

    problem_6()
    return


@app.cell
def _():
    def problem_7():
        x = list(map(int, input().split()))
        n, m = x[0], x[1]
        G = {i: [] for i in range(n)}

        for i in range(m):
            x = list(map(int, input().split()))
            b, e = x[0] - 1, x[1] - 1
            G[b].append(e)

        visited_marking_global = {i: 0 for i in range(n)}
        cycle = None

        def DFS(G, start, visited):
            stack = [(start, 0)]
            visited[start] = 1
            parent = {start: None}
        
            while stack:
                curr, idx = stack[-1]
                if idx < len(G[curr]):
                    stack[-1] = (curr, idx + 1)
                    nxt = G[curr][idx]
                    if nxt in visited and visited[nxt] == 1:
                        path = [nxt + 1]
                        temp = curr
                        while temp != nxt:
                            path.append(temp + 1)
                            temp = parent[temp]
                        path.reverse()
                        return visited, path
                    elif visited_marking_global[nxt] == 0 and nxt not in visited:
                        visited[nxt] = 1
                        parent[nxt] = curr
                        stack.append((nxt, 0))
                else:
                    visited[curr] = 2
                    stack.pop()
                
            return visited, None

        for i in range(n):
            if visited_marking_global[i] == 0:
                subgraph, found_cycle = DFS(G, i, {})
                if found_cycle is not None:
                    cycle = found_cycle
                    break
                for node in subgraph:
                    visited_marking_global[node] = 1

        if cycle is not None:
            print("YES")
            print(*cycle)
        else:
            print("NO")

    problem_7()
    return


@app.cell
def _():
    def problem_8():
        x = list(map(int, input().split()))
        n, m = x[0], x[1]
        G = {i: [] for i in range(n)}

        for i in range(m):
            x = list(map(int, input().split()))
            b, e = x[0] - 1, x[1] - 1
            G[b].append(e)

        visited_marking_global = {i: 0 for i in range(n)}
        topo_order = []
        has_cycle = False

        def DFS(G, start, visited):
            stack = [(start, 0)]
            visited[start] = 1
            order = []
        
            while stack:
                curr, idx = stack[-1]
                if idx < len(G[curr]):
                    stack[-1] = (curr, idx + 1)
                    nxt = G[curr][idx]
                    if nxt in visited and visited[nxt] == 1:
                        return None, None
                    elif visited_marking_global[nxt] == 0 and nxt not in visited:
                        visited[nxt] = 1
                        stack.append((nxt, 0))
                else:
                    visited[curr] = 2
                    order.append(curr + 1)
                    stack.pop()
                
            return visited, order

        for i in range(n):
            if visited_marking_global[i] == 0:
                subgraph, sub_order = DFS(G, i, {})
                if subgraph is None:
                    has_cycle = True
                    break
                for node in subgraph:
                    visited_marking_global[node] = 1
                topo_order.extend(sub_order)

        if has_cycle:
            print(-1)
        else:
            topo_order.reverse()
            print(*topo_order)

    problem_8()
    return


if __name__ == "__main__":
    app.run()
