import os

def main(most_often: bool = True) -> int:
    lines = []
    current_dir = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(current_dir, 'input.txt'), 'r') as f:
        lines = f.readlines()
    counts = {}
    for line in lines:
        num = int(line.strip())
        counts[num] = counts.get(num, 1) + 1
    counts_sorted = sorted(counts.items(), key=lambda x: x[1], reverse=most_often)
    return counts_sorted[0][0] * counts_sorted[1][0] * counts_sorted[2][0]

if __name__ == '__main__':
    print(main())
    print(main(False))
