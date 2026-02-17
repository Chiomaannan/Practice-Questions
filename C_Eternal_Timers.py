import sys
input = sys.stdin.readline

t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    need = (n - 1) // 2

    if min(a) > need:
        print("YES")
    else:
        print("NO")

