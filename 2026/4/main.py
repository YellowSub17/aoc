
import itertools

with open('./input.test') as f:
    contents = f.read().split('\n')[:-1]



colors = ['r','o','y','g','b','v']

class BarCode:
    def __init__(self, code):
        self.code = code
        self.sol_code = code
        self.n_unknowns = self.code.count('?')

        self.uniques = ['r','o','y','g','b','v']

        for color in colors:
            if color not in self.code:
                self.uniques.remove(color)

        if len(self.code)==self.n_unknowns:
            self.uniques.append('r')


        self.solutions = self.get_solutions()

        self.n_instruct = len(self.code)

        self.find_solution()



    def get_solutions(self):

        color_injections = itertools.product(self.uniques, repeat=self.n_unknowns)

        sols = []
        for color_injection in color_injections:
            sol = self.code
            for color in color_injection:
                sol = sol.replace('?', color, count=1)

            sols.append(sol)

        return sols



    def find_solution(self):

        for solution in self.solutions:
            sol_n_instruct, sol_code  = check_solution(solution)

            if sol_n_instruct < self.n_instruct:
                self.n_instruct = sol_n_instruct
                self.sol_code = sol_code





def check_solution(code):

    sol_n_instruct = len(code)
    sol_code = code

    # print(f'### {code}')
    for i in range(len(code)+1):
        sub_str = code[:i]

        if len(sub_str)>sol_n_instruct:
            break

        compare_str = (len(code)*(sub_str))[:len(code)]
        # print(f'{sub_str}\t{compare_str}')

        if compare_str !=code:
            continue
        else:
            sol_n_instruct = len(sub_str)
            sol_code = sub_str

    return sol_n_instruct, sol_code
















def part1():
    count = 0
    for barcode in contents:
        bc = BarCode(barcode)
        count +=bc.n_instruct
    print(count)


def part2():
    code = ''
    for line in contents:
        code += line
    print(code)

    bc = BarCode(code)








part1()





