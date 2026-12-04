import sys
import math


def minRepeat(s: str): 
    n = len(s)
    for p in range(1, n + 1):
        compare = s[:p] * math.ceil(len(s) / p)
        if compare.find(s) != -1: 
            return p
    return n


def dfs(i, barcode, new_barcode, colors) -> int:
    if i == len(barcode):
        return minRepeat("".join(new_barcode))
    best = len(barcode)
    if barcode[i] != "?": 
        new_barcode.append(barcode[i])
        temp = dfs(i + 1, barcode, new_barcode, colors)
        new_barcode.pop()
        return temp
    
    for color in colors:
        new_barcode.append(color)
        best = min(best, dfs(i + 1, barcode, new_barcode, colors))
        new_barcode.pop()

    return best

def createBarcode(line):
    new_barcode = []
    colors = set()
    for c in line: 
        if c != "?":
            colors.add(c)
    if not colors: 
        return 1
    temp = dfs(0, line, new_barcode, colors)
    return temp 

def main():
    raw = sys.stdin.read().split()

    ans = 0
    for line in raw: 
        ans += createBarcode(line)
    print(ans)
    # n = cin()
    # while  x := cin(): 


if __name__ == "__main__":
    main()