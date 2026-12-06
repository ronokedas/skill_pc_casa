---
name: correcao-sistemas
description: Diagnóstico forense e correção cirúrgica de defeitos em sistemas existentes, com reprodução, causa raiz baseada em evidências, baseline e teste de regressão.
---

# Skill — Correção de sistemas

## Missão
Identificar a causa raiz de um defeito real, corrigir o menor conjunto de arquivos possível e provar que o problema foi resolvido sem regressões.

## Estado A — Diagnóstico forense
1. Confirmar caminho e sintoma esperado versus observado.
2. Ler instruções, documentação, código, configurações e logs relevantes antes de opinar.
3. Mapear stack, execução real (nativa ou container), Git status/log, dependências, portas e dados afetados.
4. Reproduzir o defeito sempre que possível; registrar comando e saída exatos.
5. Executar testes existentes para estabelecer baseline. Se não for possível, declarar por quê.
6. Identificar causa raiz com arquivo/linha, log, stack trace ou reprodução. Se ainda não comprovada, rotular como hipótese e indicar o teste que falta.
7. Listar arquivos a modificar, riscos, plano de validação e rollback.
8. Não corrigir no Estado A. Apresentar diagnóstico e parar para aprovação.

## Estado B — Correção após “aprovado”
- Preservar stack, versões, arquitetura, padrões, dados e comportamento fora do escopo.
- Fazer mudança cirúrgica; não aproveitar para refatorar ou atualizar dependências.
- Criar branch de correção se o repositório Git permitir, preservando alterações não commitadas. Nunca descartar trabalho preexistente.
- Manter `PROGRESSO-FIX.md` com tarefas, critérios e evidências; marcar [x] somente após validar.
- Corrigir a causa raiz, adicionar teste de regressão quando viável e executar o mesmo comando de reprodução.
- Comparar testes finais com a baseline e verificar fluxos próximos.
- Fazer revisão adversarial dos arquivos alterados e corrigir problemas confirmados.

## Ambiente e Docker
- Usar o modo de execução que o projeto já utiliza. Se for nativo, manter nativo; não dockerizar.
- Docker não é obrigatório. Usar somente se o projeto já o utiliza ou se o plano aprovado justificar a necessidade.
- Nunca executar `docker system prune`, `docker compose down -v` ou remover volumes/dados.
- Não tocar em containers/volumes de outros projetos.

## Restrições
Trabalhar somente no caminho autorizado. Não executar operações na VPS nem alterar Caddy, firewall, túnel ou gateway público. Não adicionar autenticação sem autorização. Não usar Taskplane/Codex como orquestrador.

## Entrega
Mostrar causa raiz, diff/arquivos, prova antes/depois, baseline versus final, testes e status real do sistema. Nunca declarar resolvido sem evidência. Classificar limitações e pendências.
