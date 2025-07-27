def dfa_par0_impar1(cuvant):
    #dictionar pentru tranzitiile acceptate de dfa
    tranzitii={
        'q0':{'0':'q2','1':'q1'},
        'q1':{'0':'q3', '1': 'q0'},
        'q2':{'0':'q0', '1':'q3'},
        'q3':{'0':'q1', '1': 'q2'}
            }
    #initializez starea initiala si starea finala
    initial='q0'
    final='q1'

    stare_curenta = initial

    for litera in cuvant:
        if litera not in ['0','1']:
            return False
        else:
            stare_curenta=tranzitii[stare_curenta][litera] 

        #update pentru starea curenta folosind dictionarul de tranzitii


    #verificam daca starea curenta este finala dupa ce trecem prin fiecare nod al dfa-ului
    return stare_curenta==final



cuvant=input("Introduceti cuvantul: ")	
if dfa_par0_impar1(cuvant)==True:
    print(f"Cuvantul {cuvant} este acceptat de DFA")
else:
    print("Cuvantul {cuvant} nu este acceptat de DFA")
