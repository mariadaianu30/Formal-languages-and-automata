State=str
Symbol=str
Transitions=dict[State, dict[Symbol, State]]
Outputs=dict[State,Symbol]                      #am declarat niste tipuri generale

class MooreMachine:
    def __init__(self, transitions:Transitions, outputs:Outputs, start:State):      #initializare obiecte folosind tipul de functie __init__
        self.transitions=transitions
        self.outputs=outputs
        self.start=start
    
    def step(self, s:Symbol):
        self.state=self.transitions[self.state][s]          #starea curenta ia valoarea starii urmatoare pentru a evita input-ul eronat, practic masina moore genereaza un output bazat pe simbolul starii urmatoare
        return self.outputs[self.state]                     #returneaza simbolul corespunzator din lista de output-uri
    def run(self, input:str):
        self.state=self.start                                   #se initializeaza pozitia de start
        result="".join(self.step(character) for character in input)             #pentru fiecare stare din dictionarul de tranzitii se apeleaza functia step si se concateneaza caracterul returnat de functie la rezultat
        return result
moore = {
    'q0': {'0': 'q1', '1': 'q2'},
    'q1': {'0': 'q1', '1': 'q3'},
    'q2': {'0': 'q2', '1': 'q3'},
    'q3': {'0': 'q3', '1': 'q2'},
}
outputs = {'q0': 'a', 'q1': 'c', 'q2': 'a', 'q3': 'b'}


#eu am testat pe exemplul oferit in explicatia de pe link , mai exact 001101
#se introduce de la tastatura un input de tip string format din 0 si 1
input=input()
Moore1=MooreMachine(moore, outputs, 'q0')
print(Moore1.run(input))