def PumpingLemmaRegular(s,p):
    if len(s) < p:
        return [(s, '', '', 1, s)]
    results=[]

    for i in range(p + 1):  
        for j in range(i + 1, p + 1): 
            x = s[:i]
            y = s[i:j]
            z = s[j:]

            for k in range(p+1):
                pumped = x + y * k + z
                results.append((x, y, z, k, pumped))

    return results


def IsAnBn(s):
    for i in range(len(s)):
        if s[i] not in ['a', 'b']:
            return False
    first_b=s.find('b')
    if first_b == -1:
        return False 
    count_a=first_b 
    rest = s[first_b:]
    count_b = rest.count('b')

    if rest!= 'b'*count_b:
        return False
    
    return count_a == count_b 

test_string = input("Enter a string of the form a^n b^n: ")
p=int(input("Enter the pumping length p: "))


pumped_strings = PumpingLemmaRegular(test_string, p)

for x,y,z,k,pumped in pumped_strings:
    print(f"x={x} , y={y}, z={z}, k={k}")
    print(f"Pumped string: {pumped}")
    print(f"Is in language: {IsAnBn(pumped)}")
    print()