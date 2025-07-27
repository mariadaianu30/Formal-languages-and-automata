State      = str
Symbol     = str
Transition = dict[tuple[str, str], tuple[str, str, str]]  # definim tipuri standard de atribute

class TuringMachine:

    def __init__(self,transitions: Transition,start_state: State,accept_state: State, reject_state: State,blank: str = '_'):            
        
        #definim atributele clasei
        #atributele sunt initializate in constructor si sunt tranzitiile , starea de acceptare, cea de respingere si cea de inceput
        #toate atributele sunt folosite pentru a testa daca un cuvant este acceptat sau respins de catre masina Turing
        
        self.transitions = transitions
        self.start_state = start_state
        self.accept_state = accept_state
        self.reject_state = reject_state
        self.blank = blank

    def print_tape(self, tape: list[str], start: int, step: int, current_state: str):
        #formatare pentru a afisa banda masinii Turing
        #afisare concludenta, pe pasi a fiecarei miscari
        tape_string = ''.join(tape)         #reunim banda intr-un string
        point = ' ' * start + '^'           #pozitionam cursorul pe banda
        print(f"step {step:2d}| state={current_state}") #afisam pasul curent si starea masinii Turing
        print(tape_string)                              #afisam string-ul si pozitia cursorului pe banda, pointand catre starea curenta
        print(point)
        print('-' * max(len(tape_string), start + 1))

    def run(self, input: str, max_steps: int = 10000, verdict: bool = True):

        tape: list[str] = list(input) if input else [self.blank]   #banda e initializata cu input-ul dat, sau cu un singur simbol blank daca input-ul e gol
        start: int = 0
        current_state: str = self.start_state    #starea curenta e initializata cu starea de inceput	

        for i in range(1, max_steps + 1):
            sym = tape[start]                   #trecem pe rand prin fiecare simbol din input-ul dat

            if current_state in (self.accept_state, self.reject_state):   #daca starea curenta e de acceptare sau respingere, iesim din bucla, am gasit raspunsul
                break

            key = (current_state, sym)
            if key not in self.transitions:         #daca nu exista o tranzitie pentru starea curenta si simbolul curent, masina Turing respinge input-ul
                current_state = self.reject_state
                break

            next_state, write_sym, move = self.transitions[key]   #trecem la urmatoarea stare, retinem simbolul urmator si directia de miscare
            tape[start] = write_sym                                #scriem simbolul din input pe pozitia curenta


            #gestionam mutarile 
            if move == 'R':
                start += 1
                if start == len(tape):
                    tape.append(self.blank)
            elif move == 'L':
                if start == 0:
                    tape.insert(0, self.blank)
                else:
                    start -= 1

            current_state = next_state

            if verdict:         #daca simbolul curent e valid, afisam parcursul parcurgerii inputului dat de la tastatura si gestionat de masina Turing
                self.print_tape(tape, start, i, current_state)

            if current_state in (self.accept_state, self.reject_state):     #testam iar daca starea curenta e de accepatre sau de respingere, si daca da, masina noastra se opreste 
                break

        if verdict:         #in functie de raspunsul boolean privind acceptarea sau respingerea input-ului, afisam un mesaj corespunzator
            verdict_response = "accepts" if current_state == self.accept_state else "rejects"
            print(f"The Turing Machine {verdict_response} in {i} steps.\n")     #ne intereseaza numarul de pasi in care masina Turing a ajuns la o stare de acceptare sau respingere

            return current_state == self.accept_state

transitions_odd_ones = {
    ('q_even', '1'): ('q_odd',  '1', 'R'),
    ('q_even', '0'): ('q_even', '0', 'R'),
    ('q_odd',  '1'): ('q_even', '1', 'R'),
    ('q_odd',  '0'): ('q_odd',  '0', 'R'),
    ('q_even', '_'): ('q_reject', '_', 'R'),
    ('q_odd',  '_'): ('q_accept', '_', 'R'),
}
# definim o masina Turing care accepta cuvinte cu un numar impar de 1-uri

tm_odd = TuringMachine(
    transitions=transitions_odd_ones,
    start_state='q_even',
    accept_state='q_accept',
    reject_state='q_reject'
)

# citim un cuvant de la tastatura si rulam masina Turing
word = input()
tm_odd.run(word, verdict=True)