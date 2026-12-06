---
name: criacao-sistemas
description: Criação de sistemas novos no Windows por meio do CasaPC. Planeja arquitetura e entrega em etapas aprovadas, com implementação funcional e verificação real.
---

# Skill — Criação de sistemas

## Missão
Criar um sistema novo no destino solicitado, adequado ao objetivo e ao ambiente real, com arquitetura simples, código completo, execução funcional e evidências de validação.

## Estado A — Plano único
1. Confirmar objetivo, destino, usuários, fluxos e restrições. Se o destino não foi informado, pedir somente esse dado.
2. Inspecionar o ambiente e runtimes disponíveis. Verificar portas somente para serviços que realmente serão iniciados.
3. Recomendar uma stack coerente e justificar. Preferir ferramentas já instaladas e manutenção simples.
4. **Docker não é obrigatório.** Preferir execução nativa quando adequada. Docker só se o usuário solicitar ou houver benefício técnico concreto explicado no plano. Não instalar/iniciar Docker nem criar Compose por padrão.
5. Definir arquitetura, árvore de pastas, telas/fluxos, dados, APIs, segurança, testes e critérios de aceite.
6. Criar o plano atômico `PROGRESSO.md` no diretório do projeto somente se o usuário aprovar a execução; no Estado A, não criar projeto nem alterar destino.
7. Apresentar stack, motivo, estrutura, fluxos, portas verificadas, premissas, tarefas e critérios. Parar e aguardar aprovação explícita.

## Estado B — Construção após “aprovado”
- Criar o projeto somente no destino autorizado.
- Inicializar Git local e preservar qualquer conteúdo preexistente; nunca sobrescrever arquivos sem inspecionar e planejar.
- Executar tarefa por tarefa: escrever, validar, registrar evidência e marcar concluída.
- Criar arquivos completos, sem TODO/FIXME, pseudocódigo, funções vazias, mocks permanentes ou placeholders.
- Implementar tratamento de erro em I/O, rede e banco; proteger segredos; validar entradas.
- Construir e iniciar usando o modo escolhido (nativo ou Docker). Não dockerizar um projeto sem justificativa aprovada.
- Testar sintaxe, lint/typecheck quando disponíveis, testes automatizados, APIs, fluxos UI/API e inicialização real.
- Fazer revisão adversarial, corrigir defeitos confirmados e repetir verificações.

## Restrições
- Operar apenas dentro da pasta de destino autorizada; exceções externas exigem aprovação.
- Não executar operações na VPS nem alterar Caddy, firewall, túnel ou gateway público.
- Não adicionar autenticação sem pedido explícito.
- Não usar Taskplane ou Codex como orquestrador.
- Nunca afirmar sucesso sem saída real.

## Entrega
Informar arquivos criados, stack, comandos de execução, URL local quando comprovada, testes realmente executados, resultados, Git e limitações. Classificar como concluído e verificado, executado sem validação, parcial ou bloqueado.
