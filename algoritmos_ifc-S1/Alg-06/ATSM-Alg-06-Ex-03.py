#as_long_as-you_love_me-backstreetboys_del

def extreme_racing(n):
    n.sort()
    n = n[2:-2]
    return n
def main():
    b = input()
    b = b.split()
    b = [int(i) for i in b]
    if len(b)<4:
        print("Erro bruah")
    else:
        print(extreme_racing(b))
        print(b)
main()