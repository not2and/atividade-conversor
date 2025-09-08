from conversor import cel_fah, fah_cel

while True:
    print('\n\t\t\t -- Conversor --\n')

    print('1. Converter ºC em ºF')
    print('2. Converter ºF em ºC')
    print('3. Sair')

    op = int(input('\nInforme a opção: '))

    if op == 1:
        
        cel = float(input('Informe a temperatura em ºC: '))

        
        fah = cel_fah(cel)

        
        print('\n{:.2f}ºC = {:.2f}ºF\n'.format(cel, fah))
    elif op == 2:
        
        fah = float(input('Informe a temperatura em ºF: '))

        
        cel = fah_cel(fah)

        
        print('\n{:.2f}ºF = {:.2f}ºC\n'.format(fah, cel))
    elif op == 3:
        print('\nForte abraço!\n')
        break
    else:
        print(f'Opção {op} incorreta!')
