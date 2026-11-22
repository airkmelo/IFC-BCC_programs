def dif_som(n):
    x=input()
    if x != "":
        x=int(x)
        n+=x
        return dif_som(n)
    return n 
def main():
    n=0
    print(dif_som(n))
main()