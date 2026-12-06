# Exemplo — Segurança e auditoria

## Entrada

> Audite `C:\Projetos\api-clientes` em busca de segredos no repositório, dependências vulneráveis, validação de entrada e configurações inseguras. Não altere nada antes de apresentar os achados.

## Saída esperada

**Estado A:** mapear arquitetura, dependências, superfície de entrada, autenticação/autorização existentes e baseline. Procurar segredos sem revelar valores, executar scanners apenas quando já disponíveis e seguros, classificar achados por severidade/confiança e registrar evidências em `PROGRESSO-SEGURANCA.md`. Propor tarefas locais com backup e rollback. Não aplicar hardening.

**Estado B:** somente após aprovação explícita, aplicar os controles locais aprovados e executar as validações pertinentes. Não criar autenticação nova nem acessar infraestrutura remota.

*Exemplo ilustrativo; não representa uma auditoria real nem resultado de scanner.*
