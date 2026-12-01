import sys
from collections import Counter

def main():
    nums = [int(x) for x in sys.stdin.read().split()]
    freq = Counter(nums)
    freq_list = sorted(freq.items(), key=lambda x: x[1], reverse=True)

    ans = freq_list[0][0] * freq_list[1][0] * freq_list[2][0]
    print(ans)



if __name__ == "__main__":
    main()