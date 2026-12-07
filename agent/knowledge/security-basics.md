# Conhecimento Básico de Segurança

Este arquivo é a base de conhecimento que o DIO Agent usa quando o assunto é segurança.

## Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** uma fraqueza no sistema, no código ou na configuração. Exemplo: login que monta SQL juntando o que a pessoa digitou.
- **Ameaça:** quem ou o que pode explorar essa fraqueza. Exemplo: um atacante externo, um script automático, um usuário mal-intencionado.
- **Risco:** a chance da ameaça explorar a vulnerabilidade + o impacto se isso acontecer. Risco não é só "tem falha", é "o que acontece se explorarem e quão fácil é".

Sempre avalie os três juntos. Ter vulnerabilidade sem ameaça e sem impacto é diferente de ter vulnerabilidade exposta na internet com dado sensível.

## Tríade CIA: Confidencialidade, Integridade e Disponibilidade

Toda análise de segurança passa por essas três:

- **Confidencialidade:** só quem tem permissão pode ver o dado. Exemplo: senha, dado pessoal, dado financeiro não podem vazar.
- **Integridade:** o dado não pode ser alterado sem permissão. Exemplo: ninguém pode mudar saldo, nota ou permissão escondido.
- **Disponibilidade:** o sistema tem que estar no ar quando precisar. Exemplo: ataque que trava o sistema afeta a disponibilidade.

Quando avaliar uma vulnerabilidade, pergunte: ela afeta confidencialidade, integridade, disponibilidade ou mais de uma?

## Exemplo clássico: SQL Injection

É quando o código monta a consulta ao banco juntando o que a pessoa digitou, sem separar dado de comando.

O problema não é o usuário digitar algo estranho. O problema é o código confiar nessa entrada e colocar ela dentro do comando.

A correção defensiva é usar consulta parametrizada / prepared statement, onde o dado vai separado do comando, e o banco não confunde os dois.

## Boas práticas básicas

- Separe dado de comando: use consulta parametrizada
- Valide entrada no servidor, nunca só no navegador
- Use menor privilégio: o usuário do app não deve ser admin do banco
- Atualize sistema, bibliotecas e dependências
- Não exponha servidor de laboratório na internet
- Faça backup e teste a restauração
- Registre logs, mas sem vazar dado sensível no log
- Trate erros sem mostrar detalhe interno para quem atacou
- Use MFA onde for possível
- Teste em laboratório isolado, nunca em sistema de terceiros

## Como usar este arquivo

Quando a conversa for sobre vulnerabilidade, ameaça, risco ou análise de segurança, leia este arquivo antes de responder e use os conceitos dele para estruturar a análise em impacto, probabilidade e severidade.
