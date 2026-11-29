pairs = [(10, 20), (5, 8), (15, 17), (30, 50)]
closes_pair = pairs[0]
diff = abs(closes_pair[0] - closes_pair[1])
for i in range(len(pairs)):
    pair = pairs[i]
    new_diff = abs(pair[0] - pair[1])
    if new_diff < diff:
        closes_pair = pair
        diff = new_diff
print(closes_pair) 