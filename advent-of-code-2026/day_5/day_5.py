from itertools import count
import re

def button_append(num, val):
    if num == '0':
        return val

    if num > '0':
        return num + val

def button_multiply(num, val):
    return str(int(num) * int(val))

def button_divide(num, val):
    if num == '0':
        return num

    return str(int(num) // int(val))

def button_swap(num, a, b):
    num = num.replace(a, b)

    return num

def button_oct(num):
    return str(oct(int(num)))[2:]

def button_bksp(num):
    if len(num) == 1:
        return '0'
    return num[:-1]

if __name__ == "__main__":
    with open("day_5.txt") as f:
        line = f.read().strip()

    pattern = r"\[(.*?)\]"    

    matches = re.findall(pattern, line)

    unique_num = set()
    def count_1(num, presses=3):        
        unique_num.add(num)

        if presses == 0:
            return 

        for match in matches:
            new_num = None

            if "->" in match:
                new_num = button_swap(num, *match.split("->"))                
            elif match[0] == '*':
                new_num = button_multiply(num, match[1:])
            elif match[0] == '/':
                new_num = button_divide(num, match[1:])
            elif match[0].isdigit():
                new_num = button_append(num, match)
            elif match == "oct":
                new_num = button_oct(num)
            elif match == "bksp":
                new_num = button_bksp(num)

            if new_num is not None:
                if len(new_num) > 4: new_num = num
                count_1(new_num, presses - 1)
            
        return

    # Part 1
    count_1('0')
    res = sum(int(num) for num in unique_num)
    print("Part 1:", res)

    # Part 2
    def count_2(num):
        stack = [num]

        while stack:
            num = stack.pop()

            if len(num) > 4 or num in unique_num:
                continue

            unique_num.add(num)

            for match in matches:
                new_num = None

                if "->" in match:
                    new_num = button_swap(num, *match.split("->"))
                elif match[0] == '*':
                    new_num = button_multiply(num, match[1:])
                elif match[0] == '/':
                    new_num = button_divide(num, match[1:])
                elif match[0].isdigit():
                    new_num = button_append(num, match)
                elif match == "oct":
                    new_num = button_oct(num)
                elif match == "bksp":
                    new_num = button_bksp(num)

                if new_num is not None:
                    if len(new_num) > 4:
                        new_num = num

                    if new_num not in unique_num:
                        stack.append(new_num)

    unique_num = set()
    count_2('0')
    res = sum(int(num) for num in unique_num)
    print("Part 2:", res)