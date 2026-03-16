def meu_decorador(funcao_original):
        def wrapper():
                print("--- ICIANDO A EXECUÇÃO ---")
            
                funcao_original()

                print("--- FINALIZANDO A EXECUÇÃO ---")

        return wrapper


def dizer_ola():
    print("olá")

dizer_ola = meu_decorador(dizer_ola)
dizer_ola()



@meu_decorador
def dizer_tchau():
       print('valeu')

dizer_tchau()