State      = str
Symbol     = str
Transition = dict[State, dict[Symbol, tuple[State, Symbol]]]                #definim niste tipuri standard de atribute 

class MealyMachine:
    def __init__(self, transitions: Transition, start: State):              #declaram functia de tip _init_ pentru a initializa obiectele clasei
        self.transitions = transitions                      #initializam atat tranzitiile cat si starea initiala de la tastatura sau prin input in program
        self.start = start              


    def step(self, sym: Symbol):
        next_transition, output = self.transitions[self.state][sym]             #parcurgem pentru fiecare pas facut(stare_curenta) in functie de simbolul curent oferit de input 
        self.state = next_transition                                            #trecem la starea urmatoare
        return output                                                           #returnam litera de output corespunzatoare tranzitiei realizate

    def run(self, input: str) -> str:
        self.state = self.start                                                 #initializam starea de inceput
        return "".join(self.step(character) for character in input)             #returnam un sir de caractere echivalent parcurgerii transizitiilor conform input-ului 
      
mealy= {
    'q0': {'0': ('q1', 'a'), '1': ('q2', 'a')},
    'q1': {'0': ('q1', 'b'), '1': ('q3', 'c')},
    'q2': {'0': ('q3', 'c'), '1': ('q2', 'a')},
    'q3': {'0': ('q3', 'c'), '1': ('q3', 'b')},
}

#am testat pe exemplul oferit in explicatia de pe link , mai exact 01111 si am obtinut acbbb
#se introduce de la tastatura un input de tip string format din 0 si 1
input=input()
Mealy1=MealyMachine(mealy, 'q0')
print(Mealy1.run(input))