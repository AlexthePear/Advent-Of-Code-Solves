import sys
import math



def main():
    raw = sys.stdin.read().split()


    ans = 0
    line = "".join(raw)
    print(line)
    n = len(line)
    for p in range(1, n):
        pattern = list(line[:p])
        print(pattern)
        flag = True
        for j in range(p, n, p):
            for i, c in enumerate(line[j:j+p]):
                if pattern[i] != "?" and  c != "?" and pattern[i] != c:
                    flag = False
                    break
                elif pattern[i] == "?" and  c != "?":
                    pattern[i] = c
            if not flag:
                break
        if flag:
            print(p)
            return
            



if __name__ == "__main__":
    main()