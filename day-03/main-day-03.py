import time

def decode(s):
    if s == '#':
        return 1
    else:
        return 0

# PART 1
start_time = time.time()

filename = 'input.txt'

with open(filename, 'r') as f:
    data = f.readlines()

data = [list(line.replace('\n', '')) for line in data]
data = [list(map(decode, row)) for row in data]

[m, n] = [len(data), len(data[0])]

tot = 0
i = 1
while i < min(m, n):
    for j in range(0, n - i):
        for k in range(0, m - i):
            # Create masks of size "ixi" and iterate them over the length of the map
            # mask = [[k,j], [k+i,j], [k, j+i], [k+i, j+i]]
            if data[k][j] + data[k+i][j]+data[k][j+i]+data[k+i][j+i] == 4:
                tot += 1
    i += 1

print('Part 1 solution: ', tot)
print('Elapsed time:', time.time()-start_time, 'seconds')


# PART 2

start_time = time.time()

tot = 0

# i is the row nr.
i = 0
while i < n - 1:
    # For each "#" that has coordinates (i,j), the second element of the square can be found within these limits.
    # First limit: j + 1 <= x <= min(j + m - i - 1, n - 1)
    # Second limit: i >= y >= max(x + (i - n + 1), 0)
    j = 0
    while j < m - 1:        # Only until m-1, last column has no squares
        # Check if entry is 1
        if data[i][j]:
            kmin = j + 1
            kmax = min(j + m - i - 1, n - 1)+1

            for k in range(kmin, kmax):
                lmin = max(0, k + (i - n + 1))
                lmax = i + 1
                for l in range(lmin, lmax):
                    if data[l][k] and data[l+k-j][k+i-l] and data[i+k-j][j+i-l]:
                        tot+=1
        j += 1
    i += 1


print('Part 2 solution: ', tot)
print('Elapsed time:', time.time()-start_time, 'seconds')


