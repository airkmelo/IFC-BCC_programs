def check_bingo():
    ex = {'B': [0, 12, 4, 6, 0], 'I': [0, 20, 17, 0, 17], 'N': [0, 39, 10, 35, 35], 'G': [0, 0, 51, 70, 60], 'O': [0, 72, 65, 72, 79]}
    exl = list(ex.values())
    y=0
    #teste>decoluna
    for i in exl:
        for j in range(5):
            x = i[j]
            if x == 0:
                y +=1
        if y == 5:
            return True
        y = 0
    y=0
    #teste>delinha
    for i in range(5):
        for j in range(5):
            y += exl[j][i]
        if y == 0:
            return True
        y = 0
    y=0
    x=0
    #diag.norm
    for i in range(5):
        y+=exl[i][x]
        x+=1
    if y == 0:
        return True
    
    y=0
    x=-1
    #diag.inver
    for i in range(5):
        y+=exl[x][i]
        
        x+=-1
    if y == 0:
        return True
    return False

def main():
    print(check_bingo())
main()