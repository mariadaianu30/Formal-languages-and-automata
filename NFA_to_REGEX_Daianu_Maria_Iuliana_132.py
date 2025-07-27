#Exercitiul 1
#Transformare NFA in Regex

def AFE(nfa):
    for stare in stari:
      if stare in nfa:
        adunare=""
        stari_comune=set(nfa[stare][alfabet[0]])
        for i in range (1,len(alfabet)):
            stari_comune = stari_comune.intersection(set(nfa[stare][alfabet[i]]))
        if len(stari_comune)!=0:
            for litera in alfabet:
               stari_litera=set(nfa[stare][litera])
               if stari_comune.issubset(stari_litera):
                  stari_litera = stari_litera.difference(stari_comune)
                  adunare+=litera+"+"
                  nfa[stare][litera] = stari_litera
                  if len(set(nfa[stare][litera]))==0:
                     nfa[stare].pop(litera)
            adunare=adunare[:-1]               
            nfa[stare][adunare] = stari_comune      
    return nfa

def validare_stare_initiala(nfa, stare_initiala, stari):
   if len(set(nfa[stare_initiala])) != 0 or stare_initiala in stari_finale:
      stare_noua_initiala = 'q0'
      nfa[stare_noua_initiala] = {None: {stare_initiala}}
      stare_initiala = stare_noua_initiala
      stari.append(stare_initiala)
   return nfa, stare_initiala,stari

def validare_stare_finala(nfa,stari_finale,stari):
   if(len(stari_finale)>1) or len(nfa[stari_finale])!=0:
          nr_stari=len(stari)
          stare_finala_noua='q'+str(nr_stari)
          stari.append(stare_finala_noua)
          for stare_finala in stari_finale: 
            nfa[stare_finala].update({None: {stare_finala_noua}})
          stari_finale = stare_finala_noua
          nfa[stare_finala_noua] = {} 
          for litera in alfabet:
             nfa[stare_finala_noua].update({litera:{}})
          
   return nfa, stari_finale,stari

def graf_tranzitie(nfa):
   graf={}
   for stare in nfa:
      for litera in nfa[stare]:
         for stare_curenta in nfa[stare][litera]:
            if litera is None:
               graf[(stare,stare_curenta)]="lambda"
            else:
               graf[(stare,stare_curenta)]=litera
   return graf

def regex(nfa, stare_initiala, stari_finale):
   nfa=AFE(nfa)
   nfa, stare_initiala = validare_stare_initiala(nfa, stare_initiala)
   nfa, stari_finale=validare_stare_finala(nfa, stari_finale)
   
   return nfa, stare_initiala, stari_finale

def reuniune(exp1,exp2) ->str:

   if exp1==None :return exp2
   if exp2==None: return exp1
   if exp1==exp2 : return exp1
   return f"{exp1}+{exp2}"

def concatenare(exp1,exp2) ->str:
   if exp1=="lambda": return exp2
   if exp2=="lambda": return exp1
   if exp1==None :return exp2
   if exp2==None: return exp1

   if len(exp1)>2 and len(exp2)>2:
      return f"({exp1})({exp2})"
   else:
      if len(exp2)>2:
         return f"{exp1}({exp2})"
      else:
         if len(exp1)>2:
            return f"({exp1}){exp2}"
   return f"{exp1}{exp2}"

def stelare(exp) ->str:
   if exp==None: return None
   if len(exp)==1: return f"{exp}*"
   return f"({exp})*"


def eliminare_stare(graf, stari, k): 
   #R_ij ← R_ij ∪ R_ik · (R_kk)* · R_kj
   rkk=graf.get((k,k),None)
   rkk_stelat=stelare(rkk)
   
   for i in stari:
      if i==k:
         continue
      rik=graf.get((i,k))
      if rik is None:
         continue
      pref=concatenare(rik,rkk_stelat)
      
      for j in stari:
         if j!=k:
          
            rkj=graf.get((k,j))
            if rkj is not None:
      
               sufix= concatenare(pref,rkj)
   
               rij=reuniune(graf.get((i,j),None),sufix)
               graf[(i,j)]=str(rij)


   for s in stari:
      graf.pop((s, k), None)
      graf.pop((k, s), None)
   graf.pop((k, k), None)  
   
            

   stari_nou = [s for s in stari if s != k]
   return graf, stari_nou

def eliminare_stari(graf,stari):
   for k in stari[::-1]:
      if k is not stare_initiala and k is not stari_finale :
         graf,stari=eliminare_stare(graf,stari,k)
   
   return graf, stari

print(f"\nNFA initial:\n")
NFA={
    'q1':{'a':{'q1', 'q2', 'q3'}, 'b':{'q3'}},
    'q2':{'a': {'q3'}, 'b':{'q2'}},
    'q3':{'a': {}, 'b':{}}
}
stari=['q1', 'q2', 'q3']
stare_initiala="q1"
stari_finale={'q2', 'q3'}
alfabet=['a', 'b']

for key, value in NFA.items():
   print(f"{key}:{value}")
afe=AFE(NFA)
afe, stare_initiala,stari= validare_stare_initiala(afe, stare_initiala,stari)
afe, stari_finale,stari=validare_stare_finala(afe, stari_finale,stari)
graf=graf_tranzitie(afe)


graf,stari= eliminare_stari(graf,stari)

print("Regex obtinut: \n")
for key,value in graf.items():
    print(f"{value}")

# Exercitiul 2: Transformare din Regex in NFA
def operator(c)->bool:
   return c.isalnum() or c=='l'

def necesita_concatenare(curent, urmator)->bool:
   stanga= operator(curent) or curent in { '*', ')'}
   dreapta=operator(urmator) or urmator=='('

   return  stanga and dreapta

def adauga_concatenare(regex):
   regex_formatat=[]

   for poz, curent in enumerate(regex):
      regex_formatat.append(curent)

      if poz+1<len(regex):
         urmator=regex[poz+1]
         if (necesita_concatenare(curent, urmator)):
            regex_formatat.append('.')
   regex="".join(regex_formatat)
   return regex

def forma_poloneza(regex):
    prioritate = {'*': 3, '.': 2, '+': 1}
    stack = []
    output = []

    for c in reversed(regex):  
        if operator(c):
            output.append(c)
        elif c == ')':
            stack.append(c)
        elif c == '(':
            while stack and stack[-1] != ')':
                output.append(stack.pop())
            stack.pop()
        elif c in {'*', '.', '+'}:
            while (stack and stack[-1] != ')' and prioritate.get(stack[-1], 0) > prioritate[c]):
               output.append(stack.pop())
            stack.append(c)

    while stack:
        output.append(stack.pop())

    return output[::-1]


        
print("Transformare Regex in NFA:\n ")
regex="a*(a+b+(ab*)(lambda+a))"
regex=adauga_concatenare(regex)
output=forma_poloneza(regex)
print("Forma poloneza:\n")
print(output)

