---
name: redesign-sistemas
description: Auditoria e redesign de interfaces web ou desktop, preservando backend, APIs, regras de negócio e contratos existentes.
---

# Skill — Redesign de sistemas

## Missão
Modernizar interface e experiência sem quebrar o backend, os contratos de API, dados, permissões ou regras de negócio existentes.

## Estado A — Auditoria e design
1. Inspecionar projeto, stack, execução atual, rotas, telas, componentes, estilos e design tokens.
2. Mapear chamadas frontend/backend: método, URL, campos enviados, campos usados da resposta e autenticação existente. Registrar o contrato em `CONTRATO-API.md` no projeto somente conforme o escopo autorizado.
3. Verificar estado atual: build, console, telas quebradas, responsividade e fluxos críticos. Não inventar medições.
4. Identificar problemas de hierarquia, legibilidade, consistência, navegação, feedback, acessibilidade e responsividade.
5. Propor conceito visual, tokens, componentes, telas, estados de loading/vazio/erro/sucesso e plano atômico `PROGRESSO-UI.md`.
6. Preservar framework e bibliotecas atuais salvo aprovação explícita.
7. Apresentar diagnóstico, conceito, telas, APIs mapeadas, arquivos afetados, riscos e validação. Parar para aprovação.

## Estado B — Redesign após “aprovado”
- Alterar somente frontend e configurações estritamente necessárias para build do frontend.
- Não modificar backend, banco, rotas de API, autenticação ou regras de negócio.
- Preservar todas as chamadas API: método, URL, payload, resposta esperada e tratamento de erros.
- Implementar design tokens centralizados, estados completos e navegação coerente.
- Validar responsividade em larguras de 375, 768 e 1280 px quando houver ferramenta adequada.
- Validar teclado, foco, labels, aria-label, contraste WCAG AA e prefers-reduced-motion.
- Testar build, telas principais, console e chamadas API. Comparar com contrato anterior.
- Fazer revisão adversarial de acessibilidade, responsividade e regressões.

## Execução
Manter o modo de execução atual (nativo ou container). Docker não é obrigatório e não deve ser instalado ou iniciado apenas para o redesign.

## Restrições
Não tocar no backend, dados, VPS, Caddy, firewall, túnel ou gateway público. Não adicionar autenticação. Não usar Taskplane/Codex como orquestrador. Não inventar capturas, medições ou testes.

## Entrega
Informar telas alteradas, sistema visual, arquivos, evidência de preservação do contrato, validações responsivas/acessibilidade realmente executadas e limitações.
