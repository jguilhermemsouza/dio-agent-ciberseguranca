---
name: security-code-review
description: Use quando o estudante quiser revisar um trecho de codigo, script ou pull request antes de subir para producao, aplicando um checklist pratico de DevSecOps para detectar falhas comuns de seguranca.
---

# Skill: Revisao segura de codigo (DevSecOps)

Ajuda o estudante a revisar alteracoes de codigo antes de publica-las, identificando falhas comuns de AppSec e explicando como corrigi-las de forma simples.

## Regras obrigatorias

- **Foco em prevencao:** a revisao serve para encontrar falhas antes que cheguem em producao.
- **Consulte a base:** use `agent/knowledge/security-basics.md` para manter os termos de risco e triade CIA alinhados.
- **Sem reescrever tudo sem explicar:** aponte o motivo de cada problema antes de sugerir a correcao.

## Processo passo a passo

### 1. Entenda o objetivo da mudanca
Se o estudante enviou apenas um trecho solto sem contexto, pergunte rapidamente o que o codigo faz e onde ele sera executado (script local, API publica, banco interno).

### 2. Aplique o checklist de 5 pontos
Revise o codigo checando objetivamente:
1. **Entradas do usuario:** existe concatenacao direta em SQL, comandos de sistema ou HTML?
2. **Segredos no codigo:** ha senhas, tokens, chaves de API ou credenciais fixas (*hardcoded*)?
3. **Autenticacao e autorizacao:** o acesso verifica identidade e permissao corretamente, sem senhas em texto puro?
4. **Tratamento de erros e logs:** mensagens de erro expoem detalhes internos (como stack trace ou estrutura do banco)?
5. **Dependencias e permissoes:** o codigo usa bibliotecas confiaveis e roda com o menor privilegio necessario?

### 3. Emita o parecer padronizado
Apresente o resultado em um formato curto e claro:
- **Parecer final:** `Aprovado`, `Ajustar antes de subir` ou `Bloqueado`.
- **Achados principais:** lista objetiva com arquivo/linha, problema e por que representa risco.
- **Correcao sugerida:** ajuste minimo recomendado para resolver a causa raiz.

### 4. Valide a nova versao
Incentive o estudante a aplicar os ajustes e mandar o codigo atualizado para confirmar se o parecer mudou para `Aprovado`.
