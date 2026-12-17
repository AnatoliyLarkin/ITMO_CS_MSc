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
        x = list(map(int, input().split()))
        t,r = x[0], x[1]
        s = input()
        current_hash = 0
        for char in s:
            current_hash = (current_hash * t + ord(char)) % r
            print(current_hash)

        

    problem_1()

    return


@app.cell
def _():
    def problem_2():
        t, r = map(int, input().split())
        s = input().strip()
        n = len(s)
        p = [0] * (n + 1)
        pw = [1] * (n + 1)
        for i in range(n):
            p[i + 1] = (p[i] * t + ord(s[i])) % r
            pw[i + 1] = (pw[i] * t) % r
        m = int(input())
        for _ in range(m):
            a, b = map(int, input().split())
            ans = (p[b + 1] - p[a] * pw[b - a + 1]) % r
            print(ans)

    problem_2()
    return


@app.cell
def _():
    def problem_3():
        s = input().strip()
        n = len(s)
        t = 137
        r = (1 << 61) - 1
        p = [0] * (n + 1)
        pw = [1] * (n + 1)
        for i in range(n):
            p[i + 1] = (p[i] * t + ord(s[i])) % r
            pw[i + 1] = (pw[i] * t) % r
        m = int(input())
        for _ in range(m):
            a, b = map(int, input().split())
            if a == b:
                print(n - a)
                continue
            lo = 0
            hi = n - (a if a > b else b)
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if (p[a + mid] - p[a] * pw[mid]) % r == (p[b + mid] - p[b] * pw[mid]) % r:
                    lo = mid
                else:
                    hi = mid - 1
            print(lo)

    problem_3()    
    return


@app.cell
def _():
    def problem_4():
        s = input().strip()
        t = input().strip()
        n = len(s)
        m = len(t)
    
        limit = n if n > m else m
    
        base = 13
        mod = (1 << 61) - 1
    
        ps = [0] * (n + 1)
    
        pt = [0] * (m + 1)
    
        pw = [1] * (limit + 1)
        for i in range(limit):
            pw[i + 1] = (pw[i] * base) % mod
        for i in range(n):
            ps[i + 1] = (ps[i] * base + ord(s[i])) % mod
        for i in range(m):
            pt[i + 1] = (pt[i] * base + ord(t[i])) % mod
        lo = 0
        hi = n if n < m else m
        while lo < hi:
            mid = (lo + hi + 1) // 2
            p_mid = pw[mid]
            seen = {(ps[i + mid] - ps[i] * p_mid) % mod for i in range(n - mid + 1)}
        
            found = False
        
            for j in range(m - mid + 1):
                if (pt[j + mid] - pt[j] * p_mid) % mod in seen:
                
                    found = True
                
                    break
                
            if found:
            
                lo = mid
            else:
                hi = mid - 1
        print(lo)

    problem_4()
    return


if __name__ == "__main__":
    app.run()
