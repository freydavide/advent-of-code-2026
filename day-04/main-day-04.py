import time

def check_str_overlap(s1, s2):
    l1 = len(s1)
    l2 = len(s2)

    overlap_str = list(s1)

    i = 0
    while i < min(l1, l2):
        if s1[i] == '?' or s2[i] == '?':
            overlap_str[i] = s1[i] if s1[i] != '?' else s2[i]
        else:
            # No '?', check if they are the same
            if s1[i] != s2[i]:
                # No overlap possible
                return False
            else:
                overlap_str[i] = s1[i]
        i += 1

    return "".join(overlap_str)

def find_min_instructions(barcode):
    l = len(barcode)
    for i in range(1, l + 1):
        string_splits = [barcode[k:i + k] for k in range(0, l, i)]
        start_string = '?' * i
        for splits in string_splits:
            str_overlap = check_str_overlap(start_string, splits)
            if str_overlap:
                start_string = str_overlap
            else:
                # i-long splits are too short to print the barcode
                break
        if str_overlap:
            return i


# PART 1

start_time = time.time()

filename = 'input.txt'

with open(filename, 'r') as f:
    data = f.readlines()

data = [line.replace('\n', '') for line in data]

tot = 0
for barcode in data:
    tot += find_min_instructions(barcode)

print('Part 1 solution: ', tot)
print('Elapsed time:', time.time()-start_time, 'seconds')


# PART 2

start_time = time.time()

new_data = "".join(data)

tot = find_min_instructions(new_data)

print('Part 2 solution: ', tot)
print('Elapsed time:', time.time()-start_time, 'seconds')
