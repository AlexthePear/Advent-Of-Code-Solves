import sys
from collections import Counter

def main():
    raw = sys.stdin.read()
    freq = Counter(raw)
    colors = "roygbv"
    input = []
    for i in range(0, -6, -1):
        input.append(colors[i] * freq[colors[i]])
    

    input = "".join(input)
    
    curr_char = "r"
    ans = 0
    for c in input:
        curr_pos = colors.find(curr_char )
        dir_pos = colors.find(c)
        print(curr_pos,  dir_pos)
        if curr_pos == dir_pos:
            ans += 6
        elif dir_pos < curr_pos:
            ans +=  (6 - curr_pos) + dir_pos
        else: 
            ans +=  (dir_pos - curr_pos)
        curr_char = colors[dir_pos]

    print(ans)
    
    # n = cin()
    # while  x := cin(): 


if __name__ == "__main__":
    main()