import sys
import collections

def findSquares(input, i, j , n, m):
    count = 0
    for x in range(m - j):
        if (input[i][j + x] == "#" 
            and input[i + x][m] == "#" 
            and input[n][m - x] == "#" 
            and input[n - x][j] == "#"):
            count += 1
    return count

def boundingBox(input, i, j, n, m):
    count = 0
    for x in range(1, m - j):
        if i + x >= n:
            break
        count += findSquares(input, i, j, i + x, j + x)
        
    return count

def main():
    input = sys.stdin.read().split()
    # print(input)
    n = len(input)
    m = len(input[0])
    ans = 0
    for i in range(n):
        for j in range(m):
            ans += boundingBox(input, i, j, n, m)

    print(ans)


if __name__ == "__main__":
    main()