import time 

# CREDENCIAIS
usuario_admin = 'admin'
senha_admin = 'admin123'

# INTERFACE
print('=' *30)
print('SECUREACESSv2.0')
print('=' *30)

print('\nDigite suas credenciais para continuar.')

# INPUT - USUARIO / SENHA
usuario = input('Usuário: ')
senha = input('Senha: ')
print('')
print('VERIFICANDO ACESSO...')
time.sleep(2)
print('')

# ACESSO ADMIN
if usuario == usuario_admin and senha == senha_admin:
    print('''[+] AUTENTICAÇÃO CONCLUÍDA
[+] Nível de acesso: ADMINISTRADOR  ''')
    print('')
    print('=' *40)
    print('PAINEL ADMINISTRATIVO')
    print('=' *40)
    print('')
    print('''[ 1 ] Gerenciar usuários
[ 2 ] Visualizar relatórios
[ 3 ] Configurações do sistema
[ 4 ] Informações da conta''')
    print('')
    opcao = int((input('Selecione uma opção: ')))
    if opcao == 1 :
        print('[+] GERENCIAMENTO DE USUÁRIOS')
        print('')
        time.sleep(2)
        print('Função indisponível no momento.')
        print('Modulo em desenvolvimento')
    elif opcao == 2 :
        print('[+] RELATÓRIOS DO SISTEMA')
        print('')
        time.sleep(2)
        print('Status: Operacional')
        print('Sistema de autenticação: ativo')
        print('Nível de segurança: Administrador')
    elif opcao == 3 :
        print('[+] CONFIGURAÇÕES DO SISTEMA')
        print('')
        time.sleep(2)
        print('Configurações gerais do sistema')
        print('Módulo em desenvolvimento')
    elif opcao == 4 :
        print('[+] INFORMAÇÕES DA CONTA')
        print('')
        time.sleep(2)
        print('Usúario {}'.format(usuario))
        print('Nível: Administrador')
    else:
        print('Opção inválida.')
        
# ACESSO VISITANTE
elif usuario != usuario_admin and senha != senha_admin:
    print('''[+] AUTENTICAÇÃO CONCLUÍDA
[+] Nível de acesso: VISITANTE''')
    print('')
    print('=' *40)
    print('PAINEL VISITANTE')
    print('=' *40)
    print('')
    print('''[ 1 ] Informações públicas
[ 2 ] Sobre o sistema
[ 3 ] Informações da conta''')
    print('')
    opcao = int(input('Selecione uma opção: '))
    if opcao == 1 :
        print('[+] INFORMAÇÕES PÚBLICAS')
        print('')
        time.sleep(2)
        print('Bem-vindo ao SecureAcessv2.0!')
        print('Você possui acesso limitado ao sistema.')
    elif opcao == 2 :
        print('[+] SOBRE O SISTEMA')
        print('')
        time.sleep(2)
        print('SecureAcessv2.0')
        print('Sistema de controle de acesso.')
        print('Desenvolvido em Python por Gustavo Santiago.')
    elif opcao == 3 :
        print('[+] INFORMAÇÕES DA CONTA')
        print('')
        time.sleep(2)
        print('Usuário: '.format(usuario))
        print('Nível: Visitante')
    else:
        print('Opção inválida.')
        
# FINALIZANDO O SISTEMA
print('=' *40)
print('SECUREACESSv2.0')
print('SESSÃO ENCERRADA.')
print('=' *40)       