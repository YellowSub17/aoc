

colors = ['r','o','y','g','b','v']
with open('./input.prod') as f:
    contents = f.read().split('\n')[:-1]

code = ''
for line in contents:
    code += line



#15:14 - 15:38



sol_found = False
i=7

while not sol_found:
    sub_str = code[:i]
    prop_sol = (len(code)*sub_str)[:len(code)]
    print(f'SUBS:\t{sub_str}')
    print(f'CODE:\t{code}')
    print(f'PROP:\t{prop_sol}')


    sol_found=True
    for i_letter, (letter_a, letter_b) in enumerate(zip(code, prop_sol)):

        if letter_a == '?' or letter_b=='?':
            continue

        elif letter_a == letter_b:
            continue

        else:

            sol_found=False
            print(f'FAIL:\t{i_letter*' '}^')
            print()
            i+=1
            break


        # if letter_a != '?' and letter_b !='?':
            # if letter_a !=letter_b:
                # print(f'FAIL:\t{i*' '}^')
                # print()

                # sol_found=False
                # i+=i
                # break

##28672 too high

print(i)



















































