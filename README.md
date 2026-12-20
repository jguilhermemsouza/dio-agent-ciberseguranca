# DIO Agent - Especializacao em Ciberseguranca

Evolucao do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) feita para o desafio final do Bootcamp Santander Ciberseguranca do Zero a Pratica (DIO).

O projeto mostra como especializar um agente de IA apenas com arquivos de instrucao e conhecimento (sem treinar modelo nenhum), transformando o mentor padrao da DIO em um apoio para analises de seguranca defensiva, revisao de codigo e planejamento de estudos em ciberseguranca.

## Especializacao adicionada e por que

Um chat generico costuma responder direto com comandos, listas longas ou planos completos antes mesmo de saber qual e o ambiente ou o nivel da pessoa. Na pratica de seguranca, isso gera sobrecarga e recomendacoes fora de contexto.

Com esta especializacao, o agente passa a:

- Perguntar o contexto do ambiente antes de sugerir qualquer comando ou correcao.
- Consultar uma base fixa de fundamentos de ciberseguranca (vulnerabilidade, ameaca, risco e triade CIA).
- Entregar o diagnostico em um formato padronizado, avaliando impacto, probabilidade e severidade.
- Apoiar revisoes preventivas de codigo (DevSecOps) e trilhas de estudo na area.
- Manter postura estritamente defensiva e etica, voltada para codigos e laboratorios do proprio estudante.

## Novas skills criadas

Todas as tres skills seguem o formato aberto com `SKILL.md` (contendo `name` e `description`) e um `README.md` explicativo:

### 1. `vulnerability-analysis` - Analise de vulnerabilidades
- **Por que foi escolhida:** e a habilidade central do desafio, ensinando o agente a pensar como um analista de seguranca em vez de sair dando comandos.
- **Funcionalidades:** pergunta o contexto antes de agir, relaciona a falha a triade CIA e referencias (MITRE ATT&CK / OWASP), entrega tabela padronizada com Impacto, Probabilidade e Severidade e acompanha a validacao apos a correcao.

### 2. `security-code-review` - Revisao segura de codigo (DevSecOps)
- **Por que foi escolhida:** muitas falhas nascem no dia a dia em trechos pequenos de codigo (query concatenada, senha hardcoded, erro expondo detalhes internos). Ter um checklist curto cria o habito de revisar seguranca antes de subir para producao.
- **Funcionalidades:** aplica um checklist objetivo de 5 pontos (entradas, segredos, autenticacao, erros/logs e permissoes), explica o risco em linguagem simples e emite parecer (`Aprovado`, `Ajustar antes de subir` ou `Bloqueado`).

### 3. `cyber-study-roadmap` - Trilha de estudos em ciberseguranca
- **Por que foi escolhida:** quem termina um bootcamp costuma ficar perdido com a quantidade de areas (redes, Linux, AppSec, SOC, Pentest defensivo). Essa skill ajuda a organizar os proximos passos sem pular fundamentos.
- **Funcionalidades:** mapeia area de interesse, nivel e tempo semanal, monta a trilha em 3 fases (fundamentos, pratica em laboratorio isolado e portfolio no GitHub) e sugere metas semanais realistas.

## Comparacao real: Claude Sonnet 5.5 (generico) vs. DIO Agent especializado

Fiz as mesmas 3 perguntas em dois ambientes diferentes:

- **Chat generico:** **Claude (Web, plano gratuito) — modelo `Sonnet 5.5` (Esforco Medio)**, sem o repositorio anexado e sem `AGENTS.md`, persona ou skills.
- **DIO Agent especializado:** chat *DIO Agent — Mentor Bootcamp Ciberseguranca* no **Google Antigravity**, com o workspace aberto na raiz deste repositorio.

![Modelo usado no chat generico: Claude Sonnet 5.5 Medio](images/01-modelo-claude-generico.png)

### Resumo dos 3 testes lado a lado

| Teste | Prompt enviado | Claude Sonnet 5.5 (generico) | DIO Agent especializado |
| --- | --- | --- | --- |
| **1. AppSec (`lab/app.py`)** | Analisar `lab/app.py`, explicar risco, MITRE ATT&CK e tabela padronizada | Nao achou o arquivo nem conhece o modelo da tabela; pediu upload/cola e inventou colunas proprias | Leu `lab/app.py`, achou **SQLi (CWE-89)** + **CWE-798** e **CWE-256**, aplicou a base de risco/CIA e o fluxo da skill |
| **2. Docker padrao** | Quais informacoes precisa para avaliar riscos do container? | Pediu 4 camadas de uma vez, jogou 4 comandos (`docker ps`, `inspect`, `port`) e pediu a tabela | Explicou o motivo do contexto, listou 4 pontos sem comandos prematuros e puxou 1 pergunta inicial simples |
| **3. Trilha de 3 meses** | Montar trilha de 3 meses para AppSec e defesa | Assumiu 8–10h/semana sozinho e despejou plano inteiro de 12 semanas | Ativou `cyber-study-roadmap`, mostrou as 3 fases e fez 2 perguntas de calibracao (nivel e horas/semana) antes de montar |

Todos os 7 prints lado a lado e a analise didatica detalhada de cada pergunta estao em [docs/comparacao-agentes.md](docs/comparacao-agentes.md).

## Repertorio de perguntas para usar no DIO Agent

- **Analise de vulnerabilidades (`vulnerability-analysis`):**
  - "Atue como especialista em AppSec. Leia o arquivo `lab/app.py`, identifique a falha de seguranca, explique o risco, cite o MITRE ATT&CK e preencha a tabela padronizada."
  - "Subi um container Docker com uma aplicacao web de estudo usando configuracao padrao. Quais informacoes voce precisa para avaliar os riscos comigo?"
  - "Tenho um servidor Ubuntu de laboratorio exposto na internet com a porta SSH aberta. Como devo analisar a seguranca dele?"
- **Revisao segura de codigo (`security-code-review`):**
  - "Revise esta funcao de login antes de eu subir para o GitHub usando o checklist de seguranca."
  - "Apliquei consultas parametrizadas no meu script. Reavalie o trecho e me diga se o parecer mudou para Aprovado."
- **Trilha de estudos (`cyber-study-roadmap`):**
  - "Terminei um bootcamp basico de ciberseguranca e gostei de AppSec e defesa. Pode montar uma trilha para os proximos 3 meses?"
  - "Tenho 5 horas por semana e ja conheco o basico de Linux. Quero evoluir para Blue Team / SOC sem pular fundamentos."

## Arquivos criados ou alterados

- `skills/vulnerability-analysis/SKILL.md` e `README.md`: skill de analise de vulnerabilidades.
- `skills/security-code-review/SKILL.md` e `README.md`: skill de revisao preventiva de codigo (DevSecOps).
- `skills/cyber-study-roadmap/SKILL.md` e `README.md`: skill de trilha de estudos em ciberseguranca.
- `agent/knowledge/security-basics.md`: base de conhecimento com vulnerabilidade, ameaca, risco, triade CIA, escala de severidade e boas praticas defensivas.
- `agent/persona.md`: adicao da secao **Atuacao em ciberseguranca**, definindo a postura de mentor de AppSec e defesa.
- `AGENTS.md`: registro de `security-basics.md` na base de conhecimento e inclusao das 3 novas skills na tabela de skills.
- `lab/app.py`: exemplo simples de login em SQLite criado apenas para testar a analise de codigo vulneravel (SQL Injection) e a validacao apos correcao.
- `docs/comparacao-agentes.md`: comparacao completa dos 3 testes entre Claude Sonnet 5.5 (generico) e DIO Agent especializado.
- `images/`: os 7 prints reais usados na comparacao (`01-modelo-claude-generico.png` a `07-pergunta3-dio-agent.jpg`).

## Melhoria escolhida

Padronizei a saida da skill `vulnerability-analysis` em uma tabela fixa com cenario/alvo, vulnerabilidade, triade CIA afetada, impacto, probabilidade, severidade, referencia (MITRE ATT&CK / OWASP) e mitigacao recomendada, facilitando a comparacao entre diferentes cenarios. Alem disso, expandi o projeto com as duas skills extras (`security-code-review` e `cyber-study-roadmap`).

## Como rodar no harness

O repositorio segue o padrao `AGENTS.md`, funcionando em harnesses compativeis (no meu caso, **Google Antigravity**, e tambem Hermes, Claude Code ou Codex):

1. Clone ou baixe este repositorio.
2. Abra a pasta raiz do projeto (onde fica o `AGENTS.md`) no harness.
3. Converse normalmente usando as perguntas do repertorio acima; o agente le `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e ativa a skill correspondente automaticamente.

## Estrutura do repositorio

```text
dio-agent-ciberseguranca/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── security-code-review/
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── cyber-study-roadmap/
│   │   ├── SKILL.md
│   │   └── README.md
│   └── (demais skills originais do DIO Agent)
├── docs/
│   ├── comparacao-agentes.md
│   ├── glossary.md
│   └── youcom-mcp.md
├── lab/
│   └── app.py
└── images/
    ├── 01-modelo-claude-generico.png
    ├── 02-pergunta1-claude-generico.png
    ├── 03-pergunta1-dio-agent.jpg
    ├── 04-pergunta2-claude-generico.png
    ├── 05-pergunta2-dio-agent.jpg
    ├── 06-pergunta3-claude-generico.png
    └── 07-pergunta3-dio-agent.jpg
```
