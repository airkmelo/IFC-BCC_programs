def anagramas(l1,l2):
    l1 = l1.lower()
    l2 = l2.lower()
    l1r = ""
    l2r = ""
    a1a2 = set()
    a1b2 = set()
    for i in l1:
        if i != " " and i not in "!,.?;":
            a1a2.add(i)
            l1r = l1r + i
    for i in l2:
        if i != " " and i not in "!,.?;":
            a1b2.add(i)
            l2r = l2r + i
            
    intr = a1a2 & a1b2
    print(a1b2)
    print(a1a2)
    nil = a1a2 ^ a1b2
    if (intr == a1a2 or intr == a1b2) and len(l1r) == len(l2r) and nil == set():
        return True
    return False

def main():
    a1a = input()
    a1b = input()
    print(anagramas(a1a,a1b))
main()