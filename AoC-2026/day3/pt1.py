import sys
import collections

def findSquares(input, i, j, n, m):
    count = 0
    for x in range(1, n - j):
        if i + x >= m:
            break
        if input[i][j + x] == "#" and input[i + x][j] == "#" and input[i  + x][j + x] == "#":
            count += 1
    return count

def main():
    input = sys.stdin.read().split()
    # print(input)
    n = len(input)
    m = len(input[0])
    ans = 0
    for i in range(n):
        for j in range(n):
            if input[i][j] == "#":
                ans += findSquares(input, i, j, n, m)

    print(ans)


if __name__ == "__main__":
    main()