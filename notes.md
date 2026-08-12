# fazendo funcao montar build atual
- terminar funcao seguindo esta logica, le input nome do personagem se ja existe ok se nao faca com que o novo personagem
se auto escreva no fim do codigo
- config.json vai seguir algo como {nome: {dados}} dados = status base do proprio personagem + status bonus e os status finais desejados
- logica atual fazer funcao, fazer com que ele se auto escreva no final da def (foco em SE AUTO ESCREVER)

# NAO FAZER AGORA
- nao faca:
    score de artefato
    ligar artefatos + personagem
    qualquer coisa que envolva artefatos

# IDEIAS
- fazer com que o personagem receba artefatos usando o id do artefato
depois carregar procurando pelo id do artefato -> se nao achar o id significa que o arquivo foi alterado
solucao: toda vez que usar dump e load cria backup automatico no user/backup/ dentro dele fazer backup tanto dos artefatos tanto da config
se ainda assim o arquivo for perdido -> avise o usuario e peca pra ele procurar em user/backup -> usuario informa que arquivo foi perdido
-> peca pra ele informar uma nova build pro personagem sem quebrar o codigo
- fazer um arquivo json para guardar id original de conjuntos de artefato baseado no id oficial da flor do set artefato depois so fazer uma conversao matematica com uma formula que eu fiz pra descobrir id original da pena calice etc....
