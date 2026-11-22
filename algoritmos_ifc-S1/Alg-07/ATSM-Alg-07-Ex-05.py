def anagramas(l1,l2):
    a1a2 = set()
    a1b2 = set()
    for i in l1:
        a1a2.add(i)
    for i in l2:
        a1b2.add(i)
    intr = a1a2 & a1b2
    print(a1b2)
    print(a1a2)
    nil = a1a2 ^ a1b2
    if (intr == a1a2 or intr == a1b2) and len(l1) == len(l2) and nil == set():
        return True
    return False

def main():
    a1a = input()
    a1b = input()
    print(anagramas(a1a,a1b))
main()