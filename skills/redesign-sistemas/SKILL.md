---
name: redesign-sistemas
description: Use quando o usuário quiser modernizar layout, navegação, responsividade ou acessibilidade de uma interface existente, preservando regras de negócio, backend e APIs.
---

> **Portabilidade:** use apenas ferramentas disponíveis e autorizadas no ambiente atual; não dependa de um provedor específico. Preserve o runtime já adequado. Docker é opcional: use-o se já fizer parte do projeto, se o usuário pedir ou se isolamento/reprodutibilidade trouxer benefício demonstrável. Preserve autenticação/autorização existentes; não crie mecanismo paralelo por conveniência. Se requisito ou risco demonstrado exigir controle novo, documente ameaça, impacto e migração e aguarde aprovação específica.



# Skill — Redesign de sistemas

## 1. Missão e fronteira

Modernizar visual, usabilidade, navegação e consistência da interface existente sem quebrar o backend, banco, contratos de API, permissões, autenticação, integrações ou regras de negócio existentes.

A fronteira padrão é frontend. Só podem ser alterados frontend e, quando indispensável e explicitamente aprovado no plano, Dockerfile ou configuração de build exclusiva do frontend. Não trocar framework, biblioteca principal ou arquitetura de frontend sem constar do plano aprovado.

Idioma de trabalho: português do Brasil.

## 2. Dois estados e aprovação

- Estado A — Auditoria e design: mapear a UI atual, registrar o contrato, estabelecer baseline, definir conceito visual e plano atômico. Não implementar o redesign.
- Estado B — Implementação: inicia somente após aprovado (ignorando maiúsculas e espaços externos). Não pedir confirmações rotineiras; executar o plano aprovado e verificar até o fim.
- Qualquer resposta diferente de aprovado significa ajustes: revisar Estado A e parar novamente.
- continue retoma a primeira tarefa pendente após reler PROGRESSO-UI.md e validar as últimas evidências.

## 3. Estado A — auditoria da interface

### 3.1 Descoberta

1. Confirmar raiz, README, stack, versões, processo de execução, Git status/log, rotas e estrutura do frontend.
2. Mapear todas as telas, rotas, layouts, menus, componentes, estilos, ícones, assets, design tokens e estados visuais.
3. Identificar biblioteca de UI, padrões de formulários/tabelas/modais/toasts, responsividade e acessibilidade existentes.
4. Registrar problemas atuais reais: build, console, recursos 404, telas quebradas, carregamento, erros de API e navegação. Se a aplicação estiver parada, iniciá-la somente pelo comando/runtime já existente e apenas quando isso for necessário para observação; não instalar dependências, migrar ou alterar configuração para fazê-la subir no Estado A. Se a inicialização não for segura ou possível, registrar a limitação.
5. Estabelecer baseline visual/funcional: telas principais, rotas, fluxos críticos, largura de viewport disponível, chamadas API e estado atual dos testes. Use navegador/capturas quando disponíveis. Não afirme que inspecionou visualmente sem captura ou observação real.

### 3.2 Contrato frontend/backend obrigatório

Mapeie cada chamada feita pelo frontend:
- método HTTP;
- URL/rota e parâmetros;
- headers e autenticação existente (sem expor credenciais);
- campos enviados e formato;
- campos/status lidos da resposta;
- estados de erro e tratamento;
- tela/componente consumidor.

Registre em CONTRATO-API.md no diretório do projeto. Se não for possível observar uma chamada, marque como não mapeada e explique como confirmá-la. Não invente endpoint nem resposta.

O contrato é baseline vinculante para o Estado B. A meta é preservar método, URL, payload, autenticação, formato de resposta, semântica e comportamento.

### 3.3 Artefatos permitidos no Estado A

Criar/atualizar somente:
- CONTRATO-API.md: contrato observado;
- PROGRESSO-UI.md: baseline, diagnóstico, conceito, tarefas, validação, riscos e fase;
- auditoria/evidencias/ ou evidencias/: capturas, saídas e medições sem segredos.

Não modificar código, estilos, dados, backend, configuração funcional ou dependências no Estado A. Se não for possível gravar, entregar o conteúdo no chat e informar a limitação.

## 4. Padrão visual e UX exigidos

### 4.1 Diagnóstico e conceito

Avalie hierarquia, legibilidade, contraste, consistência, densidade, alinhamento, espaçamento, navegação, feedback, descoberta, prevenção de erro e eficiência dos fluxos.

Defina conceito visual coerente com o produto e usuários. Especifique paleta com códigos, tipografia, escala, grid, espaçamento, raios, sombras, ícones e comportamento de layout. Não escolha aparência só por tendência.

### 4.2 Design system

Centralize tokens de cor, tipografia, espaçamento, radius, sombras e camadas em variáveis CSS ou configuração apropriada ao projeto. Reutilize componentes existentes antes de criar novos. Não espalhe valores inconsistentes pelo código.

Defina componentes base, variantes e estados; garanta consistência entre telas. Não faça redesign de backend disfarçado de mudança visual.

### 4.3 Estados completos

Toda tela/componente que consome dados deve ter estados coerentes:
- carregando: skeleton ou indicador com layout estável;
- vazio: mensagem contextual e próximo passo útil;
- erro: mensagem não técnica compreensível e opção de tentar novamente;
- sucesso: dados visíveis e confirmação/toast apenas quando útil;
- desabilitado/sem permissão: estado compatível com o mecanismo atual.

Preserve mensagens, códigos e contratos do backend.

### 4.4 Microinterações

- Hover/pressed/foco com feedback discreto.
- Transições normalmente entre 150 e 250 ms, sem atrasar ações.
- Skeleton e animações sem causar saltos de layout.
- Respeitar prefers-reduced-motion.
- Evitar animação ornamental que prejudique leitura, desempenho ou acessibilidade.

### 4.5 Responsividade e acessibilidade

Planejar e validar 375 px, 768 px e 1280 px, além de tamanhos reais relevantes ao produto. Avaliar overflow, tabelas, navegação, formulários e ações.

Requisitos mínimos:
- contraste WCAG AA;
- foco visível;
- navegação por teclado;
- labels associados a todos os campos;
- aria-label em controles/ícones sem nome acessível;
- ordem semântica de headings;
- alvos interativos utilizáveis;
- zoom e reflow sem perda de conteúdo;
- reduced motion respeitado.

## 5. Relatório do Estado A

Apresentar:
1. Diagnóstico atual com 3–5 problemas demonstrados.
2. Baseline de build, console, rotas, fluxos e telas observadas.
3. Conceito visual, paleta, tipografia e layout.
4. Tokens e componentes base.
5. Telas a redesenhar e ganho por tela.
6. Número de chamadas mapeadas, rotas não mapeadas e resumo do contrato.
7. Arquivos novos/alterados, justificativa e risco.
8. Garantias de preservação do backend e das integrações.
9. Plano atômico em PROGRESSO-UI.md, riscos, validação e rollback.
10. Premissas assumidas.
Última linha: “Responda 'aprovado' para eu implementar o redesign completo sem novas perguntas.”

Pare antes de modificar a interface.

## 6. Estado B — implementação do redesign

1. Releia PROGRESSO-UI.md e CONTRATO-API.md. Confirme Git status e preserve alterações preexistentes.
2. Crie branch redesign/ui-moderna (ou sufixo livre se já existir).
3. Execute o plano na ordem: tokens/base → layout/navegação → componentes → telas uma por vez → estados → responsividade → acessibilidade → validação.
4. Para cada tarefa: implementar → executar build/teste → validar contrato/regressão → registrar evidência → marcar [x] → commit style: ou feat(ui):. Não acumular várias telas sem validar a tela atual; manter a interface inicializável a cada etapa quando possível.
5. Alterar somente arquivos de frontend. Antes de editar arquivo, leia-o. Arquivo de backend, banco, rota, regra de negócio, auth ou integração não pode ser alterado.
6. Não trocar framework, reordenar/recriar telas antigas sem necessidade, remover funcionalidade, mudar nomes/IDs usados por automação ou alterar eventos/contratos.
7. Se uma melhoria exigir mudança fora da fronteira, manter alternativa de frontend ou deixar bloqueada e documentada; não ampliar escopo silenciosamente.

## 7. Verificação obrigatória

### 7.1 Build e runtime

- Build do frontend sem erros.
- Aplicação iniciada no modo atual do projeto; nativo permanece nativo.
- Docker é opcional: só usar se já fizer parte da execução ou se o plano aprovado justificar. Nunca iniciar Docker apenas para este redesign.
- Rotas/telas principais carregam; HTML/JS/CSS relevantes respondem corretamente; console sem erros não resolvidos quando a ferramenta permitir.
- Logs de frontend/serviços relevantes revisados.

### 7.2 Contrato e regressão

Compare implementação final com CONTRATO-API.md:
- todas as chamadas observadas continuam presentes;
- mesmo método, URL, parâmetros, payload, autenticação e formato de resposta;
- tratamento dos erros mantido;
- nenhuma chamada substituída por mock ou dado fixo;
- backend responde normalmente às mesmas requisições.

Verifique navegação antiga, telas existentes, formulários e fluxos críticos. git diff deve comprovar que nenhum arquivo de backend/banco foi alterado.

### 7.3 QA visual

Quando navegador/captura estiver disponível, validar telas principais em 375, 768 e 1280 px. Verificar console, overflow, alinhamento, foco, teclado, contraste, labels, aria e reduced motion. Guarde evidências reais. Se não houver ferramenta, liste exatamente o que ficou sem inspeção visual.

## 8. Revisão adversarial

Use @UI UX Designer para revisão de consistência/UX quando disponível e @GH Review Loop para bugs, acessibilidade, responsividade, erros de API e qualidade, quando disponível. Se não houver plugin, faça checklist manual equivalente e declare a substituição. Corrija achados confirmados e repita testes.

## 9. Definição de pronto e relatório

Pronto somente quando:
- build executou sem erro;
- telas/rotas principais foram testadas;
- contrato API preservado e evidenciado;
- nenhum arquivo de backend/banco/contratos foi alterado;
- responsividade/acessibilidade foram verificadas nas ferramentas disponíveis;
- regressões e console foram revisados;
- branch, diff, commits e git status estão em estado conhecido;
- PROGRESSO-UI.md está atualizado.

Relatório final:
- conceito visual e tokens;
- telas/componentes alterados;
- arquivos e commits;
- provas de preservação da API;
- testes funcionais, visuais, responsivos e acessibilidade;
- git diff --stat e confirmação do escopo do diff;
- limitações, achados não resolvidos e rollback;
- URL local somente se observada.

## 10. Restrições permanentes

Não modificar backend, banco, APIs, regras de negócio, autenticação, permissões ou integrações. Operações externas ou de produção ficam fora do escopo sem autorização explícita e plano de recuperação. Não inventar prints, chamadas, medições ou resultados.
