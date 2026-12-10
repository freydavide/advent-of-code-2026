import time

# PART 1
#
# each letter has the following list [idx, cost, debt]
# -> roygbv
# -> r: [0, +0, +6]
# -> o: [1, +1, +5]
# -> y: [2, +2, +4]
# -> g: [3, +3, +3]
# -> b: [4, +4, +2]
# -> v: [5, +5, +1]
# If id > prev_id => increase by DELTA-cost. Else by debt + cost

# Command: obbvb
# "o" => +1, tot = 1
# "b" => +4, id > prev_id => tot = 1 + (4-1) = 4
# "b" => +4, id = prev_id => tot = 4 + 2 + 4 = 10
# "v" => +5, id > prev_id => tot = 10 + (5-4) = 11
# "b" => +4, id < prev_id => tot = 11 + 1 + 4 = 16


start_time = time.time()

filename = 'input.txt'
encoding = {'r': [0, 6], 'o':[1, 5], 'y': [2, 4], 'g': [3, 3], 'b': [4, 2], 'v': [5, 1]}

with open(filename, 'r') as f:
    data = f.readlines()

commands = list(str(data[0]))

tot = 0
cost_prev = 0
debt = 0
for cmd in commands:
    if encoding[cmd][0] > cost_prev:
        tot += (encoding[cmd][0] - cost_prev)
    else:
        tot += debt + encoding[cmd][0]
    debt = encoding[cmd][1]
    cost_prev = encoding[cmd][0]


print('Part 1 solution: ', tot)
print('Elapsed time:', time.time()-start_time, 'seconds')


# PART 2

start_time = time.time()

# Optimal is roygbv / rrrrvvvvbbbbbgggggyyyyyoooo => count all the letters,
# vrvbvg => 1x r / 0x o / 0x y / 1x g / 1x b / 3x v => rvvvbg
#
# 6 * (#r - 1) + (cost_v - cost_r) + 5 * (#v - 1) + (cost_b + debt_v) + ....
# 6 * (1 - 1) + (5 - 0) + 5 * (3 - 1) + (4 + 1) + 4*(1-1) +  ....

optimal_sequence = ['r', 'v', 'b', 'g', 'y', 'o']
data_string = str(data[0])

tot = 0
cost_prev = 0
debt = 6
for ch in optimal_sequence:
    nr_ch = data_string.count(ch)
    if nr_ch > 0:
        if encoding[ch][0] > cost_prev:
            tot += encoding[ch][0] - cost_prev
        else:
            tot += debt + encoding[ch][0]
        tot += 6 * (nr_ch - 1)

        debt = encoding[ch][1]
        cost_prev = encoding[ch][0]


print('Part 2 solution: ', tot)
print('Elapsed time:', time.time()-start_time, 'seconds')


