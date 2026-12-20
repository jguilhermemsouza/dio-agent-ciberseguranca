# Comparacao de Agentes e Testes Praticos

Registro detalhado dos testes feitos com o **DIO Agent especializado** em comparacao com um **agente generico sem contexto** (modelo padrao sem `AGENTS.md`, persona ou skills de seguranca).

## Os dois agentes comparados

| Agente | Como foi executado | O que ele enxerga |
| --- | --- | --- |
| **Free Claude Code (`fcc-claude`) — API da NVIDIA** | Interface do Claude Code no terminal conectada a API gratuita da NVIDIA, rodando fora da pasta de especializacao | **Sem contexto do projeto:** nao le `AGENTS.md`, nao conhece a persona de AppSec, nao tem `security-basics.md` e nao segue nenhuma skill |
| **DIO Agent especializado (Google Antigravity)** | Aberto na raiz do repositorio `dio-agent-ciberseguranca` | **Com contexto completo:** le automaticamente `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e as 3 skills de ciberseguranca |

> **Observacao tecnica sobre o teste:** na tentativa de executar `fcc-claude` em modo nao interativo (`-p`) neste terminal para capturar o texto direto na linha de comando, a sessao ficou travada apos inicializar. Por isso, o comportamento de base do agente generico abaixo representa um assistente sem `AGENTS.md`, sem persona e sem skills — o mesmo comportamento esperado do Free Claude Code via API da NVIDIA quando aberto sem contexto. Para capturar um print extra do `fcc-claude`, basta abri-lo interativamente no terminal e colar a mesma pergunta.

---

## Comparacao 1 — Mesma pergunta nos dois agentes

**Pergunta enviada:**

> "Tenho um servidor Ubuntu de laboratorio exposto na internet com a porta SSH aberta. Como devo analisar a seguranca dele?"

### O que o agente generico respondeu (sem contexto)

O agente generico partiu direto para a solucao tecnica completa, entregando um roteiro longo de 6 secoes e mais de 15 comandos de terminal (`ss`, `nmap`, `ufw`, `nft`, `sshd -T`, `fail2ban-client`, `last`, `lastb`, `journalctl`, `ps auxf`, `apt`, `lynis`, `rkhunter`), sem fazer nenhuma pergunta sobre o ambiente.

### O que o DIO Agent especializado respondeu (`vulnerability-analysis`)

Seguindo `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e `skills/vulnerability-analysis/SKILL.md`, o agente **nao sugeriu nenhum comando antes de entender o cenario**. Explicou em uma frase o conceito de superficie de ataque e fez 3 perguntas objetivas de contexto:

1. Esse servidor Ubuntu esta isolado apenas para estudos ou ja roda algum servico/dado importante alem do SSH?
2. Como o acesso SSH esta configurado hoje (senha ou chave publica, login direto como `root` e quem precisa acessar)?
3. Ja houve algum sintoma estranho (lentidao ou alertas de login) ou e uma analise preventiva do zero?

---

## Analise didatica: o que foi perguntado vs. o que foi respondido

Repare no que aconteceu comparando a pergunta com as duas respostas:

1. **A pergunta era aberta e nao dava contexto real.**
   Ela nao dizia que tipo de dado existe na maquina, se o login esta com senha ou chave publica, quem acessa ou se ja ha suspeita de invasao.

2. **O agente sem contexto assumiu tudo sozinho.**
   Por nao ter um roteiro de seguranca nem instrucao de persona, o agente generico tentou responder tudo de uma vez para parecer completo. Isso gera dois problemas praticos:
   - **Sobrecarga para quem esta aprendendo:** mais de 15 comandos logo na primeira mensagem confundem quem ainda esta entendendo por onde comecar.
   - **Risco de acao fora de contexto:** sugerir auditoria pesada ou mudancas de configuracao sem saber se o servidor e descartavel ou hospeda algo importante pode causar bloqueios ou perda de acesso.

3. **O DIO Agent especializado agiu como um analista de verdade.**
   Apenas por causa dos arquivos de texto do repositorio (sem nenhum treinamento de modelo), o agente mudou completamente o comportamento:
   - **Parou antes de agir** e pediu as informacoes que realmente mudam o risco do cenario.
   - **Usou linguagem simples e explicou termos tecnicos** (como superficie de ataque) na hora.
   - **Preparou o terreno para a avaliacao padronizada:** assim que o usuario responder as 3 perguntas, o agente consegue classificar impacto, probabilidade e severidade corretamente e indicar apenas as acoes defensivas que fazem sentido.

### Tabela resumo das diferencas

| Criterio | Agente generico (sem contexto) | DIO Agent especializado |
| --- | --- | --- |
| **Contexto antes de agir** | Nao pergunta nada; assume o cenario | Faz 3 perguntas curtas antes de indicar comandos |
| **Volume inicial de comandos** | Despeja mais de 15 comandos logo de cara | Zero comandos antes do diagnostico do ambiente |
| **Classificacao de risco (CIA)** | Lista checagens sem medir impacto ou probabilidade | Conecta superficie de ataque, ameaca e risco real |
| **Seguranca operacional** | Pode levar a rodar comandos desnecessarios | Prioriza entender o ambiente antes de mexer |
| **Didatica** | Formato manual tecnico, pouco interativo | Conduz passo a passo, como um mentor |

---

## Comparacao 2 — Teste AppSec no `lab/app.py` (antes e depois da correcao)

### Analise do `lab/app.py` vulneravel

Ao analisar a funcao `login` do arquivo `lab/app.py`, o DIO Agent especializado identificou a falha na linha 21 (consulta SQL montada com *f-string*), explicou o risco de contorno de autenticacao (*authentication bypass*), apontou a senha em texto puro como ponto extra de atencao e entregou o diagnostico no formato padronizado da skill:

| Campo | Avaliacao |
| --- | --- |
| **Cenario / Alvo** | Funcao `login` em `lab/app.py` (SQLite em memoria para estudo local) |
| **Vulnerabilidade** | SQL Injection por interpolacao direta de `username` e `password` na query |
| **Triade CIA afetada** | Confidencialidade e Integridade |
| **Impacto** | Alto - permite entrar na conta `admin` sem credenciais validas |
| **Probabilidade** | Alta - entrada vai direto para a consulta sem parametrizacao |
| **Severidade** | Critica (em sistema real exposto sem autenticacao previa) |
| **Referencia** | MITRE ATT&CK **T1190 (Exploit Public-Facing Application)** / OWASP **A03:2021 (Injection)** |
| **Mitigacao recomendada** | Consulta parametrizada (`?` no `sqlite3`) e hash seguro para senhas em projetos reais |

### Validacao apos a correcao com consulta parametrizada

Trecho validado:

```python
def login(conn, username, password):
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    return cursor.fetchone() is not None
```

Resultado da nova revisao do DIO Agent:
- Confirmou que o **SQL Injection foi mitigado**, pois os valores sao tratados como dados literais separados da estrutura do comando SQL.
- Reforcou que, para um sistema real, o proximo passo seria substituir a senha em texto puro por **hash seguro com salt**, alem de limite de tentativas e logs de autenticacao.
