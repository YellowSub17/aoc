

import itertools

buttons = "[1->9] [5] [/3] [0->1] [oct] [9] [*7] [bksp] [*9]"

# [9] [*9] [/2] [1->9] [oct] [bksp]


def buttonA(value):
    if value==0:
        return 9
    else:
        value = str(value)+'9'
        # value = '9'+str(value)
        return int(value)

def buttonB(value):
    return int(value*9)

def buttonC(value):
    return int(value/2)

def buttonD(value):
    value = str(value)
    return int( value.replace('1', '9'))



def buttonE(value):
    return int(oct(value)[2:])

def buttonF(value):
    value = str(value)
    if len(value)==1:
        return 0
    else:
        return int(value[:-1])




def button1(value):
    value = str(value)
    return int( value.replace('1', '9'))

def button2(value):
    if value==0:
        return 5
    else:
        value = str(value)+'5'
        # value = '5'+str(value)
        return int(value)

def button3(value):
    return int(value/3)

def button4(value):
    value = str(value)
    return int( value.replace('0', '1'))

def button5(value):
    return int(oct(value)[2:])

def button6(value):
    if value==0:
        return 9
    else:
        value = str(value)+'9'
        # value = '9'+str(value)
        return int(value)

def button7(value):
    return int(value*7)

def button8(value):
    value = str(value)
    if len(value)==1:
        return 0
    else:
        return int(value[:-1])

def button9(value):
    return int(value*9)


buttons =  [button1,button2,button3,button4,button5,button6,button7,button8,button9]
# buttons =  [buttonA,buttonB,buttonC,buttonD,buttonE,buttonF]










def part1():


    values_seen = {}

    press1 = itertools.product(buttons, repeat=1)
    press2 = itertools.product(buttons, repeat=2)
    press3 = itertools.product(buttons, repeat=3)

    press_all = itertools.chain(press1, press2, press3)

    for press_seq in press_all:

        value = 0
        for button_fn in press_seq:
            value = button_fn(value)

        # values_seen.add(value)
        values_seen[value] = press_seq



    # print(values_seen)
    count =0
    for value in values_seen:
        count +=value
#         print(value)
        # print(values_seen[value])

    print(count)

    # print(sum(values_seen))




def part2():
    pass


part1()


#not 10850
#not 5674
#not 12465


