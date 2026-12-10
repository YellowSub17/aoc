



seed = 'gncqthjs'
final_password_start = 1391
final_password_length = 16


# seed = 'abcde'
# # final_password_start = 60
# final_password_length = 8

minimum_seed_length = final_password_start+final_password_length








def iterate(seed, step=0):

    repeat_seq = seed[step:step+step+1]

    reverse_seq = repeat_seq[::-1]

    next_seed = seed+reverse_seq


    return next_seed




count=0
while len(seed)<minimum_seed_length:
    seed = iterate(seed, step=count)
    count+=1



print(seed[final_password_start-1:final_password_start+final_password_length-1])



seed = 'gncqthjs'
final_password_start = 1391+100000000000000
final_password_length = 16




# seed = 'abcde'
# final_password_start = 60+100000000000000
# final_password_length = 8

minimum_seed_length = final_password_start+final_password_length



seed_n = len(seed)

def get_char(n):
    print(n)
    n = n - 1

    if n < len(seed):
        return seed[n]

    step=1
    while len(seed)+ (step * (step+1))//2 <=n:
        step+=1

    step -=1
    step_start = len(seed) + (step * (step+1))//2
    step_offset = step - (n - step_start)

    return get_char(step+1 +step_offset)


password = ''
for i in range(final_password_start, final_password_start+final_password_length):
    password+=get_char(i)


print(password)




