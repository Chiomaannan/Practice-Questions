import sys
input = sys.stdin.readline

t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    total = sum(a)

    # If equal distribution impossible
    if total % n != 0:
        print(-1)
        continue

    target = total // n

    # Count friends with more than target
    k = sum(1 for x in a if x > target)

    print(k)
