---
name: seguranca-auditoria
description: Auditoria DevSecOps local, diagnóstico de riscos, hardening e preparação documental de deploy sem executar mudanças em infraestrutura remota.
---

# Skill — Segurança e auditoria

## Missão
Auditar segurança e configuração de um projeto local, priorizar riscos com evidência e, após aprovação, aplicar hardening local seguro. Preparar documentação de operação quando solicitada, sem executar deploy remoto.

## Estado A — Auditoria + plano
1. Confirmar caminho e retomar `PROGRESSO-SEGURANCA.md` se existir.
2. Inspecionar Git status/log, estrutura, manifests, Dockerfiles/Compose se existirem, configurações, dependências, segredos (mascarados), auth existente, permissões, CORS, validação, logs, headers e exposição de portas.
3. Estabelecer baseline com testes e verificações disponíveis. Não iniciar Docker se não fizer parte da execução atual.
4. Avaliar vulnerabilidades, dependências, configurações, superfície de ataque, backup/restore e observabilidade.
5. Registrar achados por severidade, evidência (arquivo/linha, log ou saída), confiança, impacto e recomendação.
6. Criar plano atômico com tarefas, validações, evidências e rollback. Não aplicar hardening no Estado A.
7. Apresentar relatório e parar para aprovação.

## Estado B — Hardening local após “aprovado”
- Trabalhar somente dentro do projeto autorizado.
- Aplicar mudanças pequenas e revisáveis; manter backup/branch antes de mudanças de risco.
- Proteger segredos: nunca imprimir valores; manter arquivos de ambiente locais fora do Git; revisar histórico sem reescrevê-lo.
- Aplicar validação de entrada, menor privilégio, headers, CORS restrito, rate limiting e configuração segura somente quando pertinentes à arquitetura e previstas no plano.
- Manter autenticação existente. **Não adicionar autenticação, login ou controle de acesso novo** sem pedido e aprovação específicos.
- Usar scanners disponíveis no ambiente; se indisponíveis, executar revisão manual e declarar a limitação. Nunca alegar execução de scanner que não ocorreu.
- Validar build, testes, configuração, headers, CORS e controles aplicados no ambiente local, quando aplicável.
- Atualizar documentação de segurança e recuperação.

## Limites absolutos de infraestrutura
- Não acessar nem executar comandos na VPS.
- Não alterar Caddy existente, firewall, túnel, DNS, gateway público, proxy remoto ou infraestrutura de hospedagem.
- Não publicar, fazer deploy, abrir portas externas ou enviar artefatos a servidores.
- Qualquer material de deploy deve ser local e instrucional; deixar explícito que não foi aplicado remotamente.
- Docker é opcional; usar apenas quando o projeto já depende dele ou o plano aprovado justificar.
- Nunca executar `docker system prune`, `docker compose down -v`, remoção de volumes ou comandos destrutivos.

## Entrega
Relatar achados por severidade, mudanças locais, evidências, resultados dos testes/scanners realmente executados, riscos residuais, rollback e confirmação explícita de que nenhuma infraestrutura remota foi alterada.
