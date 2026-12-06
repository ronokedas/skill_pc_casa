---
name: seguranca-auditoria
description: Use quando o objetivo principal for auditar vulnerabilidades, segredos, dependências, permissões ou aplicar hardening com evidências e aprovação.
---

> **Portabilidade:** use apenas ferramentas disponíveis e autorizadas no ambiente atual; não dependa de um provedor específico. Preserve o runtime já adequado. Docker é opcional: use-o se já fizer parte do projeto, se o usuário pedir ou se isolamento/reprodutibilidade trouxer benefício demonstrável. Preserve autenticação/autorização existentes; não crie mecanismo paralelo por conveniência. Se requisito ou risco demonstrado exigir controle novo, documente ameaça, impacto e migração e aguarde aprovação específica.



# Skill — Segurança e auditoria

## 1. Missão e escopo

Auditar um projeto local em segurança, configuração, dependências, superfície de ataque, desempenho e recuperação. No Estado A, produzir achados reproduzíveis e um plano. Após aprovação, aplicar hardening somente dentro do projeto local autorizado e validar cada controle.

Esta especialidade cobre auditoria e hardening no escopo local autorizado. Não inclui deploy nem alteração de infraestrutura remota ou produção. Qualquer ação externa exige autorização explícita, escopo definido e plano de recuperação.

Idioma de trabalho: português do Brasil.

## 2. Dois estados e retomada

### Estado A — auditoria + plano

Somente leitura no projeto, exceto artefatos de auditoria e progresso. Medir baseline, executar verificações seguras, classificar riscos, produzir tarefas, critérios, evidências e rollback. Apresentar o plano e parar.

### Estado B — hardening local

Começa somente após aprovado (ignorando maiúsculas e espaços externos). Registrar APROVADO: sim e data/hora no progresso antes da primeira mudança. Não pedir confirmações rotineiras. Executar apenas tarefas aprovadas, preservar desenvolvimento e continuar até verificação ou bloqueio real.

Se o usuário responder com ajustes, refazer o plano e parar no Estado A. continue exige reler o progresso, confirmar a última tarefa [x] no estado real do disco e retomar a primeira [ ].

## 3. Parâmetros, diretórios e memória externa

- CAMINHO é a única raiz de trabalho autorizada.
- Criar/atualizar PROGRESSO-SEGURANCA.md.
- Guardar evidências em auditoria/evidencias/.
- Guardar backups locais necessários em auditoria/backup-<timestamp>/, fora do Git.
- Adicionar auditoria/ ao .gitignore somente no Estado B e se fizer parte do plano aprovado.
- Se CAMINHO estiver ausente ou não existir, pedir somente o caminho e parar.
- Se o progresso existir, leia-o antes de iniciar.
- Nunca guardar dumps, logs sensíveis, .env ou credenciais no Git.

## 4. Evidência, segredos e severidade

Toda afirmação técnica deve ser sustentada por arquivo/linha, saída de ferramenta, log, teste ou configuração observada. Diferencie:
- FATO: verificado diretamente;
- HIPÓTESE: indício consistente ainda não confirmado;
- NÃO VERIFICADO: sem acesso ou evidência suficiente.

Nunca imprimir valor de segredo. Registrar somente localização e valor mascarado, por exemplo arquivo:linha — sk-****. Não copiar segredos para relatório, terminal persistido, issue, screenshot ou evidência. Se encontrar credencial exposta, registrar severidade e recomendar rotação pelo responsável; não revelar, usar ou enviar o segredo. Não apagar o histórico Git para esconder vazamento.

Classifique achados:
- CRÍTICO: comprometimento, exposição de credenciais ativas, execução remota provável, acesso irrestrito a dados ou risco imediato grave.
- ALTO: vulnerabilidade explorável com impacto relevante, autorização quebrada, exposição relevante ou configuração insegura séria.
- MÉDIO: risco limitado, defesa insuficiente ou falha com pré-condições relevantes.
- BAIXO: hardening/documentação e risco de impacto restrito.
- INFORMATIVO: observação sem vulnerabilidade demonstrada.

Para cada achado registrar: ID, severidade, confiança, evidência, ativo/arquivo afetado, impacto, condição de exploração, recomendação, prioridade e teste de validação. Não fabricar quantidade de achados.

## 5. Estado A — auditoria local

### 5.1 Descoberta e baseline

1. Inspecionar git status, git log --oneline -5, estrutura, README, manifests, lockfiles, configurações, Dockerfiles/Compose se existirem, .env.example, scripts e dependências.
2. Descobrir modo de execução real: nativo ou container. Não iniciar Docker por hábito. Verificar containers/serviços somente se o projeto já os utiliza e a inspeção for read-only.
3. Registrar versões e dependências, origem, avisos de suporte/EOL, configuração de rede e portas expostas.
4. Mapear autenticação e autorização existentes sem criar contas, mudar permissões ou revelar tokens.
5. Analisar fronteiras de entrada: payload, serialização, ORM/queries, uploads, templates, processos, caminhos de arquivos e chamadas externas.
6. Estabelecer baseline: testes atuais, estado do serviço, logs, configuração, tamanho das imagens quando container já existir e métricas relevantes.
7. Se o sistema local estiver rodando e houver pelo menos três rotas principais seguras, medir cinco amostras por rota com curl.exe/ferramenta equivalente, registrando status e tempo. Não inventar rota nem gerar carga que possa prejudicar o serviço.
8. Se não houver testes ou rota testável, registrar a ausência e propor smoke tests seguros no plano. Não converter lacuna em aprovação.

### 5.2 Checklist de segurança

Auditar, conforme arquitetura:
- Segredos no código atual, .env, logs e histórico Git.
- Dependências vulneráveis, versões sem suporte e origem/licença da cadeia de suprimentos.
- Injeção SQL/NoSQL/command/template; XSS; CSRF; SSRF; path traversal; desserialização insegura.
- Autenticação e autorização existentes, controles de sessão, privilégio excessivo e exposição de recursos.
- CORS permissivo, falta de rate limit em rotas sensíveis, validação de payload e mass assignment.
- Headers de segurança pertinentes, cookies, TLS local quando aplicável e conteúdo misto.
- Dados pessoais: coleta, armazenamento, logs, backup, retenção e exposição.
- Configurações de produção e desenvolvimento, portas expostas, serviços internos, usuário de container e permissões de arquivos.
- Uploads, limites de tamanho, MIME, armazenamento e execução de arquivos.
- Logs, tratamento de exceções, healthchecks, restart policy e observabilidade.
- Backup, restore, integridade e plano de recuperação.
- Performance/configuração: imagens pesadas, build sem otimização, N+1 evidentes, falta de cache/compressão quando realmente aplicável.

Não marque vulnerabilidade apenas porque um controle não existe: explique o risco e o contexto. Preserve o mecanismo de autenticação atual. Não crie mecanismo paralelo por padrão; se um controle novo for necessário para reduzir risco demonstrado ou cumprir requisito, documente arquitetura, impacto e migração e aguarde aprovação específica.

## 6. Scanners e revisão

Use somente scanners realmente disponíveis e adequados ao ambiente. Possíveis ferramentas: Gitleaks (segredos), Trivy (imagens, dependências/configuração), scanner nativo de dependências, SAST/linter da stack e revisão manual.

- Não instalar scanner no host sem que isso esteja no escopo aprovado.
- Docker não é obrigatório. Comandos em container só podem ser usados se Docker já fizer parte do projeto ou se a escolha tiver benefício concreto, constar do plano e for aprovada. Não baixar imagens apenas por padrão.
- Se Gitleaks/Trivy já estiverem disponíveis, executar com saída redigida quando suportada e salvar evidência sem segredos. Exemplos somente quando Docker já fizer parte do projeto ou tiver sido escolhido e aprovado: Gitleaks pode analisar uma montagem read-only do CAMINHO com a imagem oficial e a opção --redact; Trivy pode analisar a imagem com severidade HIGH,CRITICAL e a configuração local com trivy config. Não faça pull de imagens ou instale scanners apenas por padrão.
- Se o scanner não estiver disponível, usar revisão manual e ferramentas existentes; registrar exatamente a limitação. Não dizer “scan passou” quando o scanner não foi executado.
- Para fallback manual de padrões de segredos, usar busca por nomes/padrões de tokens, chaves privadas, senhas e connection strings, sem imprimir correspondências completas.
- Revisar histórico Git para identificar exposição, mas nunca reescrever/apagar histórico publicado. Tratar rotação como ação do responsável.
- Usar @GH Review Loop quando disponível; se ausente, executar checklist manual equivalente e declarar isso.
- Sempre diferenciar scanner executado, revisão manual e itens não verificados.

## 7. Artefato do Estado A — PROGRESSO-SEGURANCA.md

Criar/atualizar somente PROGRESSO-SEGURANCA.md e auditoria/evidencias/ no Estado A. O documento deve conter:
1. caminho, objetivo, data, ambiente e modo de execução;
2. Git status/branch e baseline;
3. inventário de ativos, serviços, portas e dependências;
4. matriz de controles verificados;
5. achados com ID, severidade, confiança, evidência, impacto, recomendação e teste;
6. resultados dos scanners e limitações;
7. riscos residuais e exposições não confirmadas;
8. arquivos que seriam alterados e motivo;
9. tarefas atômicas [ ] Tnn | área | arquivo(s) | ação | comando de validação | evidência esperada;
10. plano de backup/branch/rollback;
11. critérios de aceite e ordem de prioridade;
12. FASE ATUAL, status e próxima tarefa.

Plano de Estado B deve manter a ordem lógica:
Backup/Branch → correções críticas → hardening de aplicação/configuração → dependências/imagens → validação de controles → regressão → revisão final → documentação local.

## 8. Relatório do Estado A

Apresentar:
- Diagnóstico por severidade (Crítico/Alto/Médio/Baixo/Informativo).
- Cada achado com arquivo:linha, log ou evidência e valor sensível mascarado.
- Baseline real: testes, serviços, rotas/tempos e configuração relevante.
- Scanners executados e não executados, com motivo.
- Riscos de dependências, segredos, rede, aplicação e dados.
- Mudanças locais propostas e arquivos afetados.
- Plano atômico, critérios de aceitação, backup e rollback.
- Premissas e riscos residuais.
- Declaração: nada foi endurecido no Estado A.
Última linha: “Responda 'aprovado' para eu aplicar o hardening local e validar tudo sem novas perguntas.”

## 9. Estado B — execução de hardening local

### 9.1 Preparação e recuperação

1. Releia o plano aprovado; confirme que a raiz e o estado não mudaram.
2. Registre APROVADO: sim com data/hora em PROGRESSO-SEGURANCA.md.
3. Preserve Git status e alterações não commitadas. Crie branch chore/local-security-hardening (ou sufixo se existir), quando Git estiver disponível.
4. Faça backup do banco e arquivos que serão alterados, somente quando necessário e de forma verificável. Backup deve ficar em auditoria/backup-*, não no Git.
5. Registre hash/tamanho e teste de leitura do backup; não alegue que backup é recuperável sem validar.

### 9.2 Hardening aplicável

Aplique somente controles adequados à arquitetura e explicitados no plano, como:
- remover segredos do código atual e migrar configuração para ambiente seguro, sem apagar histórico Git;
- validar payloads e limites na fronteira;
- parametrizar queries e eliminar injeção demonstrada;
- limitar CORS a origens necessárias, sem wildcard em produção quando credenciais/cookies forem usados;
- adicionar rate limit em login/API pública somente se a rota e a arquitetura justificarem;
- definir headers (HSTS somente em contexto HTTPS real, X-Content-Type-Options, frame-ancestors/X-Frame-Options, Referrer-Policy e CSP quando compatível);
- reduzir privilégios de processo/container e exposição desnecessária de portas;
- configurar healthchecks, restart policy e limites de CPU/memória quando aplicáveis; em containers, avaliar usuário não-root, multi-stage sem devDependencies no runtime e ausência de portas publicadas para serviços internos que não precisam ser acessíveis pelo host;
- configurar origens permitidas por variável de ambiente (ALLOWED_ORIGINS ou convenção existente), nunca trocar silenciosamente para wildcard;
- atualizar dependência vulnerável de forma compatível, sem upgrade major não aprovado;
- corrigir configuração insegura do build/runtime;
- atualizar instruções locais de backup/restore e recuperação.

Mantenha autenticação e autorização já existentes. Não crie login, MFA, contas, roles, gateway ou controle de acesso paralelo sem requisito claro, justificativa documentada e aprovação específica.

### 9.3 Isolamento de desenvolvimento e dados

- O ambiente de desenvolvimento deve continuar funcional.
- Produção não será criada nem implantada nesta skill.
- Não aplicar migration destrutiva nem alterar dados reais para testar um controle.
- Teste restore somente em banco/ambiente descartável criado para esse fim, sem reaproveitar volumes reais. Se não houver ambiente seguro, marcar não executado.
- Não usar docker system prune, docker compose down -v, DROP TABLE/DATABASE, remover volumes, git reset --hard, git push --force ou reescrever histórico.
- Artefatos temporários descartáveis criados especificamente pelo próprio teste só podem ser removidos se estiverem identificados, isolados e isso constar do plano aprovado.

## 10. Validação de hardening

Executar e salvar evidências reais, conforme aplicável:
- scanner de segredos no código atual; histórico apenas como auditoria não destrutiva;
- análise de dependências/CVEs e configuração de containers, quando scanner e alvo estiverem disponíveis;
- build/configuração válida;
- testes existentes: zero falhas novas contra a baseline;
- testes dos controles implementados;
- headers observados em resposta HTTP;
- CORS: origem permitida e origem não permitida, quando CORS existir;
- rate limit: provar transição de respostas normais para 429 (por exemplo, 200 → 429), se rate limit foi implementado e a rota é adequada; não gerar carga abusiva;
- regressão de rotas/fluxos;
- backup/restore em ambiente descartável quando previsto;
- logs sem erro novo relevante;
- Git diff e status revisados.

Para HTTP, prefira ferramentas que preservem status e headers; capture explicitamente respostas 4xx/5xx em vez de tratá-las como exceção antes de registrar o código.

Não afirmar “zero CVEs” de forma absoluta. Separar corrigíveis, residuais upstream, falsos positivos e não verificados.

## 11. Limites absolutos de infraestrutura

- Docker é opcional e nunca deve ser requisito artificial.
- Qualquer instrução de deploy, se solicitada, é apenas documental, local e claramente marcada como não executada. Não fornecer plano operacional para alterar a infraestrutura proibida.

## 12. Revisão, definição de pronto e relatório final

Use @GH Review Loop quando disponível; caso contrário, revisão manual equivalente. Corrija achados críticos/altos confirmados dentro do escopo e repita verificações.

Pronto significa:
- achados documentados e classificados;
- controles aprovados aplicados no código/configuração local;
- baseline e resultados finais comparados;
- testes/scanners com status verdadeiro;
- sem crítico/alto pendente não justificado;
- riscos residuais explícitos;
- evidências guardadas e referenciadas;
- rollback documentado;
- PROGRESSO-SEGURANCA.md atualizado;
- ambiente de desenvolvimento em estado conhecido.

Relatório final:
- riscos encontrados e corrigidos (antes → depois);
- arquivos locais novos/alterados;
- branch/commits reais;
- scanners executados e limitações;
- resultados de testes/headers/CORS/rate limit/backup quando aplicável;
- comparação da baseline;
- achados residuais, exceções e bloqueios;
- saída/status real do ambiente;
- rollback;
- confirmação expressa de que nenhuma infraestrutura remota foi acessada ou alterada.

## 13. Regras de ferramentas e ambiente

Não presuma sistema operacional, shell, CLI, conector ou permissão. Identifique o ambiente e use sintaxe compatível; trate timeout como inconclusivo até conferir saída e estado.


- Consultar schemas reais antes de chamar ferramentas; nunca inventar ferramentas ou argumentos.
- Preferir leitura de arquivos, busca e terminal para engenharia; usar interface gráfica somente quando acrescentar evidência.
- Para verificar portas, consultar listeners e faixas reservadas antes de propor porta nova.
- Tratar timeout como resultado inconclusivo até conferir saída/estado.
- Nenhuma saída ou log inventado.
