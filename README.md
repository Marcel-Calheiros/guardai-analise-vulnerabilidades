# GuardAI - DIO Agent especializado em Análise de Vulnerabilidades

## O que foi feito.

Especializei o DIO Agent para agir como um mentor de AppSec / Blue Team.

Em vez de responder direto, ele primeiro pergunta o contexto, depois avalia impacto, probabilidade e severidade, cita a técnica no MITRE ATT&CK quando fizer sentido e orienta a correção defensiva.

Escolhi essa especialização porque é o que um profissional de segurança faz na vida real: ele não sai dando comando sem saber onde está rodando, quem acessa e qual dado está em risco.

## Arquivos criados ou alterados.

### Criados

- `skills/vulnerability-analysis/SKILL.md` - roteiro que o agente segue: contexto, identificação, conceito da exploração, impacto, probabilidade, severidade, MITRE ATT&CK, correção e validação
- `skills/vulnerability-analysis/README.md` - explicação da skill para pessoas
- `agent/knowledge/security-basics.md` - conhecimento base: vulnerabilidade, ameaça, risco, tríade CIA (confidencialidade, integridade, disponibilidade) e boas práticas
- `app.py` - exemplo vulnerável SÓ para laboratório, com login que monta SQL juntando o que a pessoa digitou, para o agente analisar

### Alterados

- `agent/persona.md` - acrescentado trecho de especialização em segurança: age como mentor de AppSec / Blue Team, pergunta contexto antes de agir, nunca ajuda a atacar sistema de terceiros
- `AGENTS.md` - acrescentado `security-basics.md` na base de conhecimento e acrescentada a skill `Análise de vulnerabilidades` na tabela de skills

## Como rodar o agente no harness

1. Clone este repositório ou baixe o ZIP
2. Abra um terminal **dentro** da pasta do projeto. Se abrir em outro lugar, o Hermes não encontra seus arquivos.
3. Rode o Hermes seguindo a documentação indicada no README original do DIO Agent
4. Peça ao agente para analisar o `app.py` como especialista em AppSec

Exemplo de prompt para testar:

> Analise esse app.py de login do meu laboratório como especialista em AppSec. Me diga qual é a falha, o impacto, a probabilidade e a severidade, cite o MITRE ATT&CK e me oriente a corrigir.

## Melhoria que eu escolhi

A melhoria foi fazer a análise sair sempre no mesmo formato: **impacto, probabilidade e severidade**.

Isso permite comparar casos diferentes e pensar como profissional, em vez de só dizer "tem uma falha".

Também escolhi a regra de ouro: **perguntar o contexto antes de sugerir qualquer comando**. Se o agente não sabe se é Ubuntu de laboratório exposto ou container isolado, ele não deve sugerir comando.

## Como validar a correção

1. Peça a análise do `app.py` vulnerável e anote o que o agente encontrou
2. Troque a montagem do SQL por consulta parametrizada / prepared statement, separando dado de comando
3. Peça uma nova varredura no código corrigido
4. Confirme que o SQL Injection foi mitigado

## 1- Nota: 

Teste feito com modelo local via Ollama / qwen2.5:1.5b rodando em container Docker, de forma fechada e local, sem conta externa e sem mandar código pra fora. Não é só demonstração, é prova de conceito com controle total do ambiente.

## 2- Nota:

Correção do MITRE: T1190 - Exploit Public-Facing Application.
Tem que usar o ? porque ele separa o que a pessoa digitou do comando. Assim o banco não confunde dado com comando.
Esse ataque parece simples, mas ainda é muito usado porque muita gente não sabe disso, e deixa uma brecha grande para atacantes.
