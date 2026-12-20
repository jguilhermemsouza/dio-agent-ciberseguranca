# Fundamentos de Ciberseguranca

Arquivo de referencia usado pelo DIO Agent durante analises de vulnerabilidades e duvidas de seguranca defensiva.

## Conceitos centrais

- **Vulnerabilidade:** fraqueza em codigo, configuracao, arquitetura ou processo que pode ser explorada (ex.: consulta SQL montada por concatenacao de texto, porta administrativa exposta sem restricao).
- **Ameaca:** agente ou evento com potencial de explorar uma vulnerabilidade e causar dano (ex.: atacante externo, script automatizado, erro operacional).
- **Risco:** combinacao entre a **probabilidade** de uma ameaca explorar uma vulnerabilidade e o **impacto** que isso causaria ao sistema ou aos dados.

## Triade CIA

- **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados acessem a informacao.
- **Integridade:** garantir que dados e configuracoes nao sejam alterados de forma indevida.
- **Disponibilidade:** garantir que sistemas e servicos continuem acessiveis para usuarios legitimos.

## Escala pratica de severidade

Para padronizar a avaliacao entre casos:

- **Baixa:** exploracao dificil ou impacto limitado, sem exposicao direta de dados sensiveis.
- **Media:** requer condicoes especificas ou acesso parcial, podendo expor informacoes secundarias ou degradar parte do servico.
- **Alta:** exploracao viavel com impacto relevante em dados sensiveis, contas de usuario ou disponibilidade.
- **Critica:** exploracao direta (frequentemente remota e sem autenticacao) com comprometimento total de dados, sistema ou privilegios administrativos.

## Boas praticas defensivas

- **Validacao e parametrizacao de entradas:** nunca concatenar entrada do usuario diretamente em consultas SQL, comandos de sistema ou HTML; usar consultas parametrizadas (prepared statements).
- **Menor privilegio:** conceder a usuarios, servicos e aplicacoes apenas as permissoes estritamente necessarias.
- **Reducao da superficie de ataque:** fechar portas e servicos desnecessarios e restringir acessos administrativos (como SSH) por firewall, chave publica e desativacao de login como root.
- **Atualizacoes e gerenciamento de patches:** manter sistema operacional, bibliotecas e servicos atualizados.
- **Logs e monitoramento:** registrar eventos de autenticacao e erros relevantes para detectar comportamentos anomalos rapidamente.
