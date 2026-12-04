
import numpy as np


with open('./input.prod') as f:
    contents = f.read().split('\n')[:-1]


NY = len(contents)
NX = len(contents[0])



def find_square(y0, x0, dx):



    x1 = x0+dx
    y1 = y0+dx


    if y1>=NY or x1>=NX:
        return False

    c0 = contents[y0][x0]=='#'
    c1 = contents[y0][x1]=='#'
    c2 = contents[y1][x1]=='#'
    c3 = contents[y1][x0]=='#'

    return c0 and c1 and c2 and c3



def find_rotated_sqaure(y0, x0, dy, dx):

    #only find rotated sqaures, not sqaure sqaures
    if dx < 1 or dy<1:
        return False

    x1 = x0+dx
    y1 = y0+dy

    if y1>=NY or x1>=NX:
        return False

    if y1<0 or x1<0:
        return False

    x2 = x1-dy
    y2 = y1+dx

    if y2>=NY or x2>=NX:
        return False

    if y2<0 or x2<0:
        return False

    x3 = x2-dx
    y3 = y2-dy

    if y3>=NY or x3>=NX:
        return False

    if y3<0 or x3<0:
        return False


    # print(f'{x0=}, {y0=}')
    # print(f'{x1=}, {y1=}')
    # print(f'{x2=}, {y2=}')
    # print(f'{x3=}, {y3=}')



    c0 = contents[y0][x0]=='#'
    c1 = contents[y1][x1]=='#'
    c2 = contents[y2][x2]=='#'
    c3 = contents[y3][x3]=='#'

    return c0 and c1 and c2 and c3



def part2():
    square_count = 0

    for i_row, row in enumerate(contents):
        for i_col, col in enumerate(contents):
            print(f'{i_row}\t{i_col}')

            if contents[i_row][i_col] =='.':
                continue
            else:
                # print(f'Found Tree: {i_row=} {i_col=}')

                for dx in range(1, NX-i_col):
                    if find_square(i_row, i_col, dx):
                        square_count+=1
                    for dy in range(1, NX-i_row):

                        # print(f'\tLooking ahead: {dx=}, {dy=}')
                        if find_rotated_sqaure(i_row, i_col, dy, dx):
                            square_count +=1




    print(square_count)























def part1():


    square_count = 0

    for i_row, row in enumerate(contents):
        for i_col, col in enumerate(contents):

            if contents[i_row][i_col] =='.':
                continue
            else:
                # print(f'Found Tree: {i_row=} {i_col=}')

                for dx in range(1, NX-i_col):

                    # print(f'\tLooking ahead: {dx=}')

                    if find_square(i_row, i_col, dx):
                        square_count+=1



    print(square_count)








# part1()

part2()




