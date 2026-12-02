import time
import numpy as np

# PART 1

start_time = time.time()

filename = 'input.txt'

with open(filename, 'r') as f:
    data = f.readlines()

ID_list = []
for line in data:
    ID_list.append(int(line))

# find max value of the list
max_value = max(ID_list)
counter_list = [0]*max_value
ID_nr = len(ID_list)
for i in range(ID_nr):
    counter_list[ID_list[i] - 1] += 1

# Find the top 3 occurrences
sol = 1
counter_list_ = counter_list.copy()
for i in range(3):
    max_occurrence_ID = counter_list_.index(max(counter_list_))
    print(max_occurrence_ID)
    counter_list_[max_occurrence_ID] = -1
    sol *= (max_occurrence_ID+1)

print('Part 1 solution: ', sol)
print('Elapsed time:', time.time()-start_time, 'seconds')


# PART 2

start_time = time.time()

# Find the least 3 occurrences
sol = 1
counter_list_ = counter_list.copy()
counter_list_ = [np.inf if val == 0 else val for val in counter_list_]
for i in range(3):
    min_occurrence_ID = counter_list_.index(min(counter_list_))
    print(min_occurrence_ID)
    counter_list_[min_occurrence_ID] = np.inf
    sol *= (min_occurrence_ID+1)


print('Part 2 solution: ', sol)
print('Elapsed time:', time.time()-start_time, 'seconds')


