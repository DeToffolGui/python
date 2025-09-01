trabalho = float(input('Insira a nota do trabalho: '))
prova = float(input('Insira a nota da prova: '))
exame = float(input('Insira a nota do exame: '))

nota = ((trabalho*2) + (prova*3) + (exame*5))/10

if nota>=8 and nota <=10:
    print('CONCEITO A')
else:
    if nota>=7 and nota <8:
        print('CONCEITO B')
    else:
        if nota>=6 and nota <7:
            print('CONCEITO C')
        else:
            if nota>=5 and nota <6:
                print('CONCEITO D')
            else:
                print('CONCEITO E')



