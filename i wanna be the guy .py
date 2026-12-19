n = int(input())
p = list(map(int, input().split()))[1:]
q = list(map(int, input().split()))[1:]

ans = set(p) | set(q)

if len(ans) == n:
    print("I become the guy.")
else:
    print("Oh, my keyboard!")
