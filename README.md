# DIO Agent - Especializacao em Ciberseguranca

Evolucao do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) feita para o desafio final do Bootcamp Santander Ciberseguranca do Zero a Pratica (DIO).

A ideia do projeto e mostrar como especializar um agente de IA apenas com arquivos de instrucao e conhecimento (sem treinar modelo nenhum), transformando o mentor padrao da DIO em um apoio para analises de seguranca defensiva.

## Especializacao adicionada e por que

Um chat generico costuma responder direto com comandos ou codigo antes mesmo de saber qual e o ambiente. Na pratica de seguranca, isso pode gerar recomendacoes erradas ou fora de contexto.

Com esta especializacao, o agente passa a:

- Perguntar o contexto do ambiente antes de sugerir qualquer comando ou correcao.
- Consultar uma base fixa de fundamentos de ciberseguranca (vulnerabilidade, ameaca, risco e triade CIA).
- Entregar o diagnostico em um formato estruturado, avaliando impacto, probabilidade e severidade.
- Manter postura estritamente defensiva e etica, voltada para codigos e laboratorios do proprio estudante.

## Arquivos criados ou alterados

- `skills/vulnerability-analysis/SKILL.md`: roteiro passo a passo que o agente segue ao analisar vulnerabilidades.
- `skills/vulnerability-analysis/README.md`: explicacao da skill em linguagem simples para quem consulta o repositorio.
- `agent/knowledge/security-basics.md`: base de conhecimento com conceitos de vulnerabilidade, ameaca, risco, triade CIA, escala de severidade e boas praticas defensivas.
- `agent/persona.md`: adicao da secao **Atuacao em ciberseguranca**, definindo a postura de mentor de AppSec e defesa.
- `AGENTS.md`: registro de `security-basics.md` na base de conhecimento e inclusao da skill `vulnerability-analysis` na tabela de skills.
- `lab/app.py`: exemplo simples de login em SQLite criado apenas para testar a analise de codigo vulneravel (SQL Injection) e a validacao apos correcao.
- `images/`: pasta reservada para os prints dos testes realizados no agente.

## Melhoria escolhida

Alem de seguir o roteiro basico pedido no desafio, padronizei a saida da analise dentro de `skills/vulnerability-analysis/SKILL.md`: toda avaliacao gera a mesma tabela com cenario/alvo, vulnerabilidade, triade CIA afetada, impacto, probabilidade, severidade, referencia (MITRE ATT&CK / OWASP) e mitigacao recomendada. Isso facilita comparar diferentes cenarios de codigo e infraestrutura.

## Como rodar no harness

O repositorio segue o padrao `AGENTS.md`, entao pode ser aberto em harnesses compativeis (no meu caso, **Google Antigravity**, mas tambem funciona no Hermes, Claude Code ou Codex):

1. Clone ou baixe este repositorio.
2. Abra a pasta raiz do projeto (onde fica o `AGENTS.md`) no harness de sua preferencia.
3. Converse normalmente descrevendo um codigo de laboratorio ou cenario de seguranca; o agente le `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e aplica a skill `vulnerability-analysis` automaticamente.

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
│   └── (demais skills originais do DIO Agent)
├── docs/
├── lab/
│   └── app.py
└── images/
```

## Evidencias dos testes (em andamento)

Pasta `images/` preparada para receber os prints da execucao no chat:

1. Analise inicial do `lab/app.py` vulneravel (SQL Injection, risco, referencia MITRE ATT&CK e sugestao de correcao).
2. Nova revisao apos corrigir o `lab/app.py` com consulta parametrizada.
3. Teste da skill `vulnerability-analysis` com cenario de servidor Ubuntu de laboratorio exposto na internet, mostrando o agente perguntando o contexto antes de sugerir comandos.
