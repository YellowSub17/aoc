


import itertools

buttons = "[1->9] [5] [/3] [0->1] [oct] [9] [*7] [bksp] [*9]"

# [9] [*9] [/2] [1->9] [oct] [bksp]

# def buttonA(value):
    # if value==0:
        # return 9
    # else:
        # value = str(value)+'9'
        # # value = '9'+str(value)
        # return int(value)

# def buttonB(value):
    # return int(value*9)

# def buttonC(value):
    # return int(value/2)

# def buttonD(value):
    # value = str(value)
    # return int( value.replace('1', '9'))



# def buttonE(value):
    # return int(oct(value)[2:])

# def buttonF(value):
    # value = str(value)
    # if len(value)==1:
        # return 0
    # else:
        # return int(value[:-1])

# buttons =  [buttonA,buttonB,buttonC,buttonD,buttonE,buttonF]



def button0(value):
    value = str(value)
    return int( value.replace('1', '9'))

def button1(value):
    if value==0:
        return 5
    elif len(str(value))>=4:
        return value
    else:
        value = str(value)+'5'
        return int(value)

def button2(value):
    return int(value/3)

def button3(value):
    value = str(value)
    return int( value.replace('0', '1'))

def button4(value):
    new_value = int(oct(value)[2:])
    if len(str(new_value))>4:
        return value
    else:
        return new_value

def button5(value):
    if value==0:
        return 9
    elif len(str(value))>=4:
        return value
    else:
        value = str(value)+'9'
        return int(value)

def button6(value):
    new_value = value*7
    if len(str(new_value))>4:
        return value
    return new_value

def button7(value):
    value = str(value)
    if len(value)==1:
        return 0
    else:
        return int(value[:-1])

def button8(value):
    new_value = value*9
    if len(str(new_value))>4:
        return value
    return new_value


button_fns =  [button0,button1,button2,button3,button4,button5,button6,button7,button8]

button_dicts = []

for button_fn in button_fns:
    button_dict = {}
    for i in range(10000):
        button_dict[i] = button_fn(i)

    button_dicts.append(button_dict)



reachable_numbers = set()
proc_queue = {0}



loops = 0

#while there are numbers to be processed
while len(proc_queue)>0:
    print(loops, end='\r')
    # print(reachable_numbers)
    # print(proc_queue)

    #grab the next number to be processed.
    number_to_check = proc_queue.pop()
    #add it to the reachable numbers
    reachable_numbers.add(number_to_check)


    for button_dict in button_dicts:

        button_output = button_dict[number_to_check]

        if button_output in reachable_numbers:
            continue
        else:
            proc_queue.add(button_output)

    loops +=1
    # if loops>2:
        # break


print(reachable_numbers)
print(sum(reachable_numbers))















def part2():
    pass


