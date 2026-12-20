# Skill: Security Code Review (`security-code-review`)

Skill voltada para revisao preventiva de codigo (DevSecOps), criada para ajudar estudantes a checar scripts e funcoes antes de publicar no GitHub ou em producao.

## Por que foi escolhida

Muitas falhas de seguranca nascem em pequenos trechos de codigo no dia a dia (como uma query concatenada ou uma chave esquecida no arquivo). Trazer um checklist curto para a revisao de codigo ajuda a criar o habito de seguranca desde o desenvolvimento.

## Funcionalidades

- Aplica um checklist direto de 5 pontos (entradas, segredos, autenticacao, erros/logs e permissoes).
- Explica a causa raiz de cada problema encontrado em linguagem simples.
- Emite um parecer objetivo (`Aprovado`, `Ajustar antes de subir` ou `Bloqueado`) e reavalia apos a correcao.
