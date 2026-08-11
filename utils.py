def create_dashboard(titulo, opcoes):
    while True:
        #mostrar titulo centralizado

        print('{ . ', '_' * len(titulo), titulo, '_' * len(titulo), ' . }')
        print()
        for i, opt in enumerate(opcoes.split(';'), start=1):
            print(f'[ {i} ] {opt}')
        print('[ 0 ] Sair')
        print()
        x = input('Digite: ')
        
        # validacoes

        try:
            x = int(x)
        except ValueError:
            input( 'Numero invalido...') ; continue

        if x > len(opcoes.split(';')) or x < 0:
            input("escolha invalida...") ; continue

        return x

