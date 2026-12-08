



# seed = 'gncqthjs'
# final_password_start = 1391+100000000000000
# final_password_start = 1391
# final_password_length = 16




seed = 'abcde'
# final_password_start = 60+100000000000000
final_password_start = 60
final_password_length = 8

minimum_seed_length = final_password_start+final_password_length






def iterate(seed, step=0):

    repeat_seq = seed[step:step+step+1]

    reverse_seq = repeat_seq[::-1]

    next_seed = seed+reverse_seq

    return next_seed



count=0
while len(seed)<minimum_seed_length:
    print(count, sep='\r')
    seed = iterate(seed, step=count)
    count+=1




# print(seed[final_password_start-1:final_password_start+final_password_length-1])




#............????????????????



def iterate2(seed)






