def nfa_implementare(cuvant):
    initial={'q0'} 
    final={'q3','q4'}           #initializam starea initiala si starile finale sub forma de multime
    tranzitii={
        'q0':{ '0':{'q1','q0'}, '1':{'q0', 'q2'}},
        'q1':{ '0': set(), '1': {'q3'}},
        'q2':{'0':{'q4'}, '1':set()}            #retinem tranzitiile pentru fiecare nod cu multimea de stari aferente acestuia intr-un dictionar
    }

    stari_curente=initial

    for litera in cuvant:
        if litera not in ['0', '1']:            #daca litera din cuvant e diferita de 0 sau 1 exclude cuvantul
            return False
        stari_viitoare=set()
        for stare in stari_curente:
            if stare in tranzitii and litera in tranzitii[stare]:
                stari_viitoare.update(tranzitii[stare][litera])
        stari_curente=stari_viitoare
        if not stari_curente:
            return False
    return len(stari_curente.intersection(final))>0         #testam daca ne aflam sau nu in stare curenta dupa parcurgerea intregului cuvant


cuvant=input("Introduceti aici cuvantul: ")
if nfa_implementare(cuvant):
    print(f"Cuvantul {cuvant} e acceptat de NFA")

else:
    print(f"Cuvantul {cuvant} nu e acceptat de NFA")            