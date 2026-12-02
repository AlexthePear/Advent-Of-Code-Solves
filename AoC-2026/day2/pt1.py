import sys
import collections

def main():
    raw = sys.stdin.read()
    colors = "roygbv"
    curr_char = "r"
    ans = 0
    for c in raw:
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