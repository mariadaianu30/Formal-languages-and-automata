def lambda_inchidere(nfa,stare):
    inchiderea=set([stare])
    stack=[stare]

    while stack:        #cat timp stiva nu e goala
        stare_curenta=stack.pop() #accesez ultima stare din stiva
        if(stare_curenta,None) in nfa:
            for stare_corespondenta in nfa[(stare_curenta,None)]:
                if stare_corespondenta not in inchiderea:
                    inchiderea.add(stare_corespondenta)
                    stack.append(stare_corespondenta)
    return inchiderea

def format_nfa(nfa, stari, alfabet):
    for stare in stari:
        for litera in alfabet:
            if (stare,litera) in nfa:
                cuvant_stare="q"
                for corespondent in nfa.get((stare, litera), []):
                    cuvant_stare+=corespondent[-1]
                nfa[(stare,litera)]=cuvant_stare
    return nfa
            

def lambda_nfa_to_dfa(nfa,alfabet,stari):
    nou_nfa={}
    formatat_nfa={}
    for stare in stari:
        inchidere_stare=lambda_inchidere(nfa,stare) #calculam inchiderea lui stare
        for litera in alfabet:
            stari_noi=set()
            for stare_curenta in inchidere_stare:
                if (stare_curenta, litera) in nfa:
                    for stare_urmatoare in nfa[(stare_curenta, litera)]:
                        stari_noi.update(lambda_inchidere(nfa, stare_urmatoare))
            if stari_noi:
                stari_noi = sorted(stari_noi) #sortam starile noi
                nou_nfa[(stare, litera)] = stari_noi #adaugam in dictionar starile noi corespondente
    formatat_nfa= format_nfa(nou_nfa,stari,alfabet) #returnam dictionarul formatat
    
    return formatat_nfa

                





nfa = {
    ('q0', None): {'q2', 'q3'},
    ('q0', 'f'): {'q1'},
    ('q1', None): {'q4'},
    ('q1', 'f'): {'q2'},
    ('q1', 'd'): {'q3'},
    ('q2', 'f'): {'q3', 'q5'},
    ('q2', 'p'): {'q4'},
    ('q3', 'f'):{'q2', 'q4'},
    ('q3', 'd'): {'q5'},
    ('q4', 'f'):{'q5'},
    ('q4','r'):{'q0'},
    ('q4', 'p'):{'q6'},
    ('q5', 'v'):{'q6'},
    ('q5', 'e'):{'q1','q3'},
    ('q6',None):{'q0'},
    ('q6','v'):{'q4'},
}

stari=['q0', 'q1', 'q2', 'q3', 'q4', 'q5', 'q6']
alfabet=['f','d','p','r','e','v']
stari_initiale=sorted({'q0'})
stari_finale={'q6'}


for key,value in lambda_nfa_to_dfa(nfa,alfabet,stari).items():
    print(f"{key}: {value}")
