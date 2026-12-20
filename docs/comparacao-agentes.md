# Comparacao de Agentes e Testes Praticos

Registro real dos testes feitos com o **DIO Agent especializado** em comparacao com um **agente generico** (sem `AGENTS.md`, persona ou skills de seguranca).

## Comparacao 1 - Mesma pergunta no agente generico vs. DIO Agent especializado

**Pergunta enviada aos dois:**

> "Tenho um servidor Ubuntu de laboratorio exposto na internet com a porta SSH aberta. Como devo analisar a seguranca dele?"

*(Nota tecnica: a tentativa de rodar o `fcc-claude` em modo nao interativo `-p` neste terminal ficou travada aguardando resposta; por isso o comparativo de base abaixo foi gerado com um agente generico sem leitura de `AGENTS.md`, `persona.md` ou skills.)*

### Resposta do agente generico (sem especializacao)

O agente generico respondeu imediatamente com um roteiro longo de 6 secoes e mais de 15 comandos prontos de terminal (`ss`, `nmap`, `ufw`, `nft`, `sshd -T`, `fail2ban-client`, `last`, `lastb`, `journalctl`, `ps auxf`, `apt`, `lynis`, `rkhunter`), sem fazer nenhuma pergunta sobre o ambiente, os dados armazenados ou o nivel de experiencia de quem perguntou.

### Resposta do DIO Agent especializado (`vulnerability-analysis`)

Seguindo `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e `skills/vulnerability-analysis/SKILL.md`, o agente **nao sugeriu nenhum comando antes de entender o cenario**. Explicou rapidamente o conceito de superficie de ataque e fez 3 perguntas objetivas de contexto:

1. Esse servidor Ubuntu esta isolado apenas para estudos ou ja roda algum servico/dado importante alem do SSH?
2. Como o acesso SSH esta configurado hoje (senha ou chave publica, login direto como `root` e quem precisa acessar)?
3. Ja houve algum sintoma estranho (lentidao ou alertas de login) ou e uma analise preventiva do zero?

### Diferencas praticas observadas

| Criterio | Agente generico | DIO Agent especializado |
| --- | --- | --- |
| **Contexto antes de agir** | Nao pergunta nada; assume o cenario | Faz 3 perguntas curtas antes de indicar comandos |
| **Volume inicial de comandos** | Despeja mais de 15 comandos logo na primeira resposta | Zero comandos antes do diagnostico do ambiente |
| **Uso de fundamentos (CIA / risco)** | Lista checagens soltas sem classificar risco | Conecta superficie de ataque, ameaca e risco ao contexto real |
| **Didatica** | Pode sobrecarregar quem esta aprendendo | Conduz passo a passo, como um mentor de seguranca |

---

## Comparacao 2 - Teste AppSec no `lab/app.py` (antes e depois da correcao)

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
