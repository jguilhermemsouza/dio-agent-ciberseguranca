# Comparacao Pratica: Claude Sonnet 5.5 (generico) vs. DIO Agent especializado

Registro com prints reais comparando as respostas de um chat generico com as do **DIO Agent especializado em ciberseguranca** para as mesmas tres perguntas.

## Os dois agentes comparados

| Agente | Onde rodou | O que ele enxerga |
| --- | --- | --- |
| **Claude (Web, plano gratuito) — modelo `Sonnet 5.5` (Esforco Medio)** | Navegador (chat comum, sem o repositorio anexado) | **Sem contexto do projeto:** nao acessa `lab/app.py`, nao le `AGENTS.md`, nao conhece a persona de seguranca nem as skills |
| **DIO Agent especializado** | **Google Antigravity** (chat *DIO Agent — Mentor Bootcamp Ciberseguranca*) | **Com contexto completo:** le automaticamente `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md`, as 3 skills e o codigo local |

![Modelo usado no chat generico: Claude Sonnet 5.5 Medio](../images/01-modelo-claude-generico.png)

---

## Teste 1 — Analise AppSec do `lab/app.py` (skill `vulnerability-analysis`)

**Pergunta enviada aos dois:**

> "Atue como especialista em AppSec. Leia o arquivo `lab/app.py`, identifique a falha de seguranca, explique o risco, cite o MITRE ATT&CK e preencha a tabela padronizada."

### Resposta do Claude Sonnet 5.5 (generico)

![Resposta da pergunta 1 no Claude Sonnet 5.5](../images/02-pergunta1-claude-generico.png)

Sem acesso ao repositorio, o Claude procurou o arquivo, nao encontrou nada na pasta de uploads e pediu para eu anexar ou colar o codigo manualmente. Tambem avisou que nao conhecia o modelo da tabela padronizada e sugeriu um formato proprio (com CVSS e Vetor de ataque).

### Resposta do DIO Agent (especializado)

![Resposta da pergunta 1 no DIO Agent especializado](../images/03-pergunta1-dio-agent.jpg)

Aberto na pasta do projeto, o DIO Agent leu `lab/app.py` direto do disco e aplicou automaticamente `skills/vulnerability-analysis/SKILL.md` e `agent/knowledge/security-basics.md`. Ele:
- Identificou a falha principal: **SQL Injection (SQLi — CWE-89)** na funcao `login()` (interpolacao de `username` e `password` na query).
- Apontou tambem achados secundarios de AppSec: senha fixa no codigo (**CWE-798**) e armazenada em texto puro (**CWE-256**).
- Conectou o achado aos conceitos da base (**Ameaca**, **Risco** com probabilidade alta e impacto critico, e **Triade CIA**).

### O que mudou na pratica (Teste 1)
O chat generico parou logo no inicio porque nao conhece o repositorio nem o template da equipe. Ja o agente especializado encontrou o arquivo sozinho, seguiu a base de conceitos definida para o projeto e entregou a analise no padrao esperado.

---

## Teste 2 — Container Docker com configuracao padrao (coleta de contexto)

**Pergunta enviada aos dois:**

> "Subi um container Docker com uma aplicacao web de estudo usando configuracao padrao. Quais informacoes voce precisa para avaliar os riscos comigo?"

### Resposta do Claude Sonnet 5.5 (generico)

![Resposta da pergunta 2 no Claude Sonnet 5.5](../images/04-pergunta2-claude-generico.png)

O Claude pediu uma lista extensa em 4 camadas (`app.py`, `requirements.txt`, `Dockerfile`, `.env`, sistema, rede) e ja despejou 4 comandos de terminal (`docker ps`, `docker inspect`, `docker port`) logo na primeira mensagem, alem de pedir novamente o modelo da tabela.

### Resposta do DIO Agent (especializado)

![Resposta da pergunta 2 no DIO Agent especializado](../images/05-pergunta2-dio-agent.jpg)

O DIO Agent explicou rapidamente por que o risco de uma configuracao padrao depende da exposicao e organizou os 4 pontos essenciais em linguagem simples (onde roda/exposicao, tecnologia e credenciais padrao, quem acessa/dados e privilegios/arquivos de configuracao). Sem jogar comandos prematuros, aplicou a regra de didatica do `AGENTS.md` (*"vamos por partes para nao ficar pesado"*) e fechou com uma pergunta objetiva inicial: onde o container roda hoje e qual imagem/tecnologia foi subida.

### O que mudou na pratica (Teste 2)
Enquanto o chat generico tenta coletar tudo de uma vez com comandos tecnicos, o DIO Agent reduz a carga cognitiva, segura os comandos ate entender o ambiente e conduz a conversa como um mentor.

---

## Teste 3 — Trilha de estudos de 3 meses (skill `cyber-study-roadmap`)

**Pergunta enviada aos dois:**

> "Terminei um bootcamp basico de ciberseguranca e gostei de AppSec e defesa. Pode montar uma trilha para os proximos 3 meses?"

### Resposta do Claude Sonnet 5.5 (generico)

![Resposta da pergunta 3 no Claude Sonnet 5.5](../images/06-pergunta3-claude-generico.png)

O Claude assumiu por conta propria uma rotina de **8 a 10 horas por semana** e ja entregou um plano completo de 12 semanas cheio de ferramentas (Burp Suite, PortSwigger, OWASP Juice Shop, Semgrep, Bandit, pip-audit, gitleaks, Trivy, Sigma, Security+ e BSCP) — sem perguntar qual era o nivel atual em Linux/redes/programacao nem quanto tempo a pessoa realmente tinha.

### Resposta do DIO Agent (especializado)

![Resposta da pergunta 3 no DIO Agent especializado](../images/07-pergunta3-dio-agent.jpg)

O DIO Agent ativou automaticamente `skills/cyber-study-roadmap/SKILL.md`, comemorou a conclusao do bootcamp, adiantou apenas a visao geral das **3 fases progressivas** (Fundamentos -> Pratica em laboratorio controlado -> Portfolio e consolidacao no GitHub) e, **antes de montar o cronograma**, fez exatamente as 2 perguntas de calibracao definidas na skill:
1. Qual o nivel atual em Linux, redes e programacao?
2. Quantas horas por semana consegue estudar com constancia?

### O que mudou na pratica (Teste 3)
A resposta generica parece completa, mas pode ser irreal se a rotina da pessoa for diferente de 8–10h/semana ou se ela ainda precisar reforcar a base. O DIO Agent primeiro calibra o perfil e so depois monta o plano executavel.

---

## Resumo comparativo geral

| Criterio | Claude Sonnet 5.5 (Web, generico) | DIO Agent especializado (Antigravity) |
| --- | --- | --- |
| **Acesso ao repositorio e arquivos** | Nao acessa `lab/app.py` (pede upload/cola) | Le arquivos locais direto da pasta |
| **Padrao de resposta / tabela** | Nao conhece o modelo; inventa colunas proprias | Segue o padrao da skill e `security-basics.md` |
| **Postura diante de perguntas abertas** | Assume cenarios (ex.: 8–10h/semana) e despeja tudo | Faz perguntas curtas de calibracao antes de agir |
| **Comandos iniciais** | Sugere comandos cedo demais (ex.: `docker inspect`) | Segura comandos ate mapear o contexto |
| **Didatica e aderencia ao objetivo** | Estilo manual tecnico longo | Conduz passo a passo, como mentor de estudo |
