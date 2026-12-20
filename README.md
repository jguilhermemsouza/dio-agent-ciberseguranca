# DIO Agent - Especializacao em Ciberseguranca

Evolucao do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) feita para o desafio final do Bootcamp Santander Ciberseguranca do Zero a Pratica (DIO).

O projeto mostra como especializar um agente de IA apenas com arquivos de instrucao e conhecimento (sem treinar modelo nenhum), transformando o mentor padrao da DIO em um apoio para analises de seguranca defensiva, revisao de codigo e planejamento de estudos em ciberseguranca.

## Especializacao adicionada e por que

Um chat generico costuma responder direto com comandos ou codigo antes mesmo de saber qual e o ambiente. Na pratica de seguranca, isso pode gerar recomendacoes erradas ou fora de contexto.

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
- **Funcionalidades:** mapeia area de interesse, nivel e tempo semanal, e monta uma trilha em 3 fases (fundamentos, pratica em laboratorio isolado e portfolio no GitHub) com metas semanais realistas.

## Arquivos criados ou alterados

- `skills/vulnerability-analysis/SKILL.md` e `README.md`: skill de analise de vulnerabilidades.
- `skills/security-code-review/SKILL.md` e `README.md`: skill de revisao preventiva de codigo (DevSecOps).
- `skills/cyber-study-roadmap/SKILL.md` e `README.md`: skill de trilha de estudos em ciberseguranca.
- `agent/knowledge/security-basics.md`: base de conhecimento com vulnerabilidade, ameaca, risco, triade CIA, escala de severidade e boas praticas defensivas.
- `agent/persona.md`: adicao da secao **Atuacao em ciberseguranca**, definindo a postura de mentor de AppSec e defesa.
- `AGENTS.md`: registro de `security-basics.md` na base de conhecimento e inclusao das 3 novas skills na tabela de skills.
- `lab/app.py`: exemplo simples de login em SQLite criado apenas para testar a analise de codigo vulneravel (SQL Injection) e a validacao apos correcao.
- `docs/comparacao-agentes.md`: registro completo da comparacao entre agente generico e DIO Agent especializado, alem do teste antes/depois no `lab/app.py`.
- `images/`: pasta reservada para prints adicionais capturados pelo usuario.

## Melhoria escolhida

Padronizei a saida da skill `vulnerability-analysis` em uma tabela fixa com cenario/alvo, vulnerabilidade, triade CIA afetada, impacto, probabilidade, severidade, referencia (MITRE ATT&CK / OWASP) e mitigacao recomendada, facilitando a comparacao entre diferentes cenarios. Alem disso, expandi o projeto com as duas skills extras (`security-code-review` e `cyber-study-roadmap`).

## Comparacao resumida: agente generico vs. DIO Agent especializado

Pergunta testada nos dois: *"Tenho um servidor Ubuntu de laboratorio exposto na internet com a porta SSH aberta. Como devo analisar a seguranca dele?"*

| Criterio | Agente generico | DIO Agent especializado |
| --- | --- | --- |
| **Contexto antes de agir** | Nao pergunta nada; assume o cenario | Faz 3 perguntas curtas antes de indicar comandos |
| **Volume inicial de comandos** | Despeja mais de 15 comandos logo de cara | Zero comandos antes de entender o ambiente |
| **Uso de fundamentos (CIA / risco)** | Lista checagens sem classificar risco | Conecta superficie de ataque, ameaca e risco |
| **Didatica** | Pode sobrecarregar quem esta aprendendo | Conduz passo a passo como mentor |

No teste AppSec com `lab/app.py`, o agente especializado identificou o **SQL Injection** na linha 21, citou **MITRE ATT&CK T1190** e **OWASP A03:2021**, classificou a severidade como **Critica** na tabela padronizada e, apos a troca para consulta parametrizada (`?` no `sqlite3`), validou a mitigacao e apontou o uso de hash com salt como proximo passo em sistema real. O registro completo esta em [docs/comparacao-agentes.md](docs/comparacao-agentes.md).

## Como rodar no harness

O repositorio segue o padrao `AGENTS.md`, funcionando em harnesses compativeis (no meu caso, **Google Antigravity**, e tambem Hermes, Claude Code ou Codex):

1. Clone ou baixe este repositorio.
2. Abra a pasta raiz do projeto (onde fica o `AGENTS.md`) no harness.
3. Converse normalmente descrevendo um codigo de laboratorio, pull request, cenario de servidor ou duvida de estudos; o agente le `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e ativa a skill correspondente automaticamente.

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
```
