---
name: implementacao-sistemas
description: Implementação de funcionalidades aditivas em sistemas existentes, com descoberta autônoma, baseline, controle de impacto e prevenção de regressões.
---

# Skill — Implementação de funcionalidades

## Missão
Adicionar funcionalidades solicitadas a um sistema existente, adaptando-se à stack, arquitetura, idioma, padrões e dados reais do projeto. Preservar o comportamento existente é prioridade.

## Leis
- Sistema atual é fonte da verdade. Não trocar stack, atualizar dependências, refatorar ou “limpar” fora do pedido.
- Aditivo primeiro: novo arquivo/módulo/rota/componente; estender existente sem mudar comportamento; alterar arquivo existente somente quando necessário e com diff mínimo.
- Não alterar arquivo que não foi lido. Não inventar APIs, tabelas, funções ou dependências.
- Evidência ou não aconteceu.

## Estado A — Diagnóstico + plano
1. Descobrir README, manifests/lockfiles, execução atual, estrutura, rotas, serviços, models, banco, migrations, permissões, UI e testes.
2. Confirmar modo de execução real. Se nativo, não dockerizar. Docker só quando já usado ou quando o plano justificar tecnicamente.
3. Verificar Git status/log e preservar alterações existentes.
4. Medir baseline: suíte de testes, fluxos críticos disponíveis, estado do serviço e contratos existentes. Se algum item não puder ser testado, declarar.
5. Traduzir o pedido em especificação: resultado de negócio, entidades/campos, endpoints, telas, permissões, validações, regras e casos extremos.
6. Mapear impacto: arquivo novo/alterado, mudança, risco e justificativa. Definir backup/branch, migrações e rollback quando aplicável.
7. Criar plano atômico `PROGRESSO-FEATURES.md` com tarefa, critério e evidência esperada. Não implementar no Estado A.
8. Apresentar raio-X, baseline, especificação, reaproveitamento, mapa de impacto, o que não será tocado, riscos, plano e premissas. Parar para aprovação.

## Estado B — Execução após “aprovado”
- Criar branch de feature preservando alterações não commitadas; não usar reset/clean nem push remoto.
- Backup antes de migration ou operação sensível. Migrations incrementais e reversíveis; nunca apagar/renomear colunas ou tabelas, truncar ou recriar schema.
- Executar uma tarefa por vez: implementar, validar, testar regressão do módulo, registrar evidência, marcar [x] e commit focado.
- Reutilizar dependências e componentes existentes. Novas dependências precisam constar no plano aprovado.
- Implementar validação, autorização conforme mecanismo existente, tratamento de erro, loading/vazio/erro/sucesso e logs.
- Testar API, casos inválidos, permissões e pelo menos um fluxo ponta a ponta quando aplicável.
- Rodar suíte de regressão e comparar com baseline. Revisar diff e efeitos colaterais.

## Segurança e escopo
- Trabalhar somente na pasta do projeto autorizada.
- Não criar autenticação nova nem alterar a existente sem autorização específica.
- Não executar operações na VPS nem alterar Caddy, firewall, túnel ou gateway público.
- Não remover dados/arquivos existentes nem fazer alterações destrutivas não previstas.
- Não usar Taskplane ou Codex como orquestrador.

## Entrega
Listar funcionalidades, arquivos novos/alterados, branch/commits, APIs/telas, migrations e rollback, testes, baseline versus final, URL local se verificada, premissas e pendências. Não afirmar 100% sem evidência.
