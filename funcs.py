

def splitter(a):
    b = a.split()
    return b

def counter_word(a: list) -> int:
    count = 0
    amt = len(a)
    for i in range(amt):
        count += 1
    return count

def counter_letter(a: list):
    count = 0
    temp = "".join(a)
    new_list = list(temp)
    amt = len(new_list)
    for i in range(amt):
        count += 1
    return count

def counter_num(a: list):
    pass
