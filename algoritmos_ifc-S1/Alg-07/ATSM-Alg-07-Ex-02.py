def sets_tolist(m,n):
    l = []
    a = m & n
    for i in a:
        l.append(int(i))
    l.sort()
    return l
def main():
    #a1 = set(input().split())
    #s1 = set(input().split())
    a1 = {'69', '2', '9', '77', '10', '98', '8', '3', '789', '1', '62', '7'}
    s1 = {'2', '5', '4', '9', '10', '77', '3', '6', '1', '7'}
    print(sets_tolist(a1,s1))
main()