def mdc(a,b):
    if b ==0:
        return a
    else:
        c = a%b
        return mdc(b,c)
    
def main(): 
    x=int(input())
    y=int(input())
    print(mdc(x,y))
main()