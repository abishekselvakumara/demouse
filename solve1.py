K = 10
nums = [3, 7, 5, 5, 1, 9, 2, 8]

count = {}

# frequency count
for n in nums:
    count[n] = count.get(n, 0) + 1

pairs = 0

# find valid pairs
for n in list(count.keys()):
    t = K - n

    if n not in count:
        continue

    # case 1: n + n = K
    if n == t:
        pairs += count[n] // 2
        count[n] = count[n] % 2

    # case 2: pair with different numbers
    elif t in count:
        m = min(count[n], count[t])
        pairs += m
        count[n] -= m
        count[t] -= m

# leftover = remaining unpaired elements
leftover = sum(count.values())

print("Valid Pairs:", pairs)
print("Leftover Elements:", leftover)
