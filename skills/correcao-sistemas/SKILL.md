---
name: correcao-sistemas
description: Use quando um sistema existente apresentar erro, travamento, regressão, falha de inicialização ou comportamento incorreto e o usuário pedir diagnóstico ou correção.
---

> **Portabilidade:** use apenas ferramentas disponíveis e autorizadas no ambiente atual; não dependa de um provedor específico. Preserve o runtime já adequado. Docker é opcional: use-o se já fizer parte do projeto, se o usuário pedir ou se isolamento/reprodutibilidade trouxer benefício demonstrável. Preserve autenticação/autorização existentes; não crie mecanismo paralelo por conveniência. Se requisito ou risco demonstrado exigir controle novo, documente ameaça, impacto e migração e aguarde aprovação específica.



# Skill — Correção de sistemas

## 1. Missão

Encontrar a causa raiz de um defeito real, corrigir o menor conjunto de arquivos possível e provar que o problema foi resolvido sem degradar comportamentos que já funcionavam. A stack, os padrões e a arquitetura atuais são a fonte da verdade.

Idioma de trabalho: português do Brasil.

## 2. Contrato de operação: dois estados

### Estado A — diagnóstico forense

Investigar com evidências, reproduzir o defeito, medir a baseline, registrar a hipótese/causa, definir escopo e plano cirúrgico. Não corrigir código ou configuração funcional. Encerrar e aguardar aprovação.

### Estado B — correção

Começa somente após aprovado (ignorando maiúsculas e espaços externos). Não pedir novas confirmações rotineiras. Executar o plano aprovado, retestar e continuar até comprovação ou bloqueio externo real.

Se o usuário responder com ajustes, atualizar o diagnóstico/plano e parar novamente no Estado A. “continue” retoma a primeira tarefa pendente após reler o progresso e verificar se a última tarefa marcada continua válida.

## 3. Regras de diagnóstico: nunca adivinhar

- Ler o arquivo antes de opinar sobre ele.
- Não declarar causa raiz baseada somente em sintoma, nome de arquivo ou palpite.
- Evidência aceitável: reprodução real, saída de comando, arquivo/linha, stack trace, log, resposta HTTP, teste ou estado observável.
- Se a causa ainda não estiver comprovada, chamar de HIPÓTESE, indicar confiança e executar no Estado A somente inspeções/testes seguros para diferenciá-la.
- Formular uma hipótese por vez e escolher o menor teste que possa confirmá-la ou descartá-la.
- Distinguir erro de ferramenta, timeout, falta de permissão, resultado vazio e defeito do sistema.
- Nunca esconder exceções, remover teste, alterar resultado de teste ou mudar várias variáveis sem identificar a causa.

## 4. Estado A — investigação e plano

### 4.1 Descoberta

1. Confirmar caminho, sintoma observado e comportamento esperado a partir do pedido.
2. Ler instruções locais, README, manifests, lockfiles, configurações, rotas, código e logs pertinentes.
3. Mapear stack, versões, modo real de execução, processos, portas, dependências, banco e integrações afetadas.
4. Consultar git status e git log --oneline -10, se Git existir. Preservar alterações não commitadas, arquivos não rastreados e trabalho anterior.
5. Inspecionar apenas serviços relevantes. Não iniciar Docker por padrão: confira Compose/processos nativos conforme o sistema realmente opera. Se o projeto é nativo, mantenha nativo.
6. Reproduzir o bug com o menor comando ou fluxo seguro possível. Registrar comando exato, entrada, saída, data e resultado.
7. Rodar a suíte existente sem alterar dados reais. Se o teste puder escrever dados, usar ambiente de teste seguro ou não executar até planejar isolamento.
8. Registrar baseline: testes que passam/falham, estado dos serviços, resposta do fluxo afetado e fluxos vizinhos. Se a reprodução falhar intermitentemente, documentar amostras e condições.
9. Seguir fluxo de execução/dados desde entrada até a saída para identificar causa raiz e impacto.

### 4.2 Artefatos permitidos no Estado A

Criar/atualizar somente:
- PROGRESSO-FIX.md: diagnóstico, baseline, plano atômico, riscos, rollback, tarefas, evidências e fase atual.
- auditoria/evidencias/ ou evidencias/ do projeto: saídas de diagnóstico que não contenham segredos.

Não alterar código, banco, configuração funcional, dependências, serviços ou dados do usuário durante Estado A. Se esses artefatos não puderem ser gravados, apresente o relatório no chat e informe a limitação.

### 4.3 Estrutura obrigatória do PROGRESSO-FIX.md

- Sintoma observado e resultado esperado.
- Ambiente/stack e modo de execução.
- Causa raiz comprovada ou hipótese, confiança e evidência.
- Comando/fluxo exato de reprodução.
- Baseline dos testes e fluxos afetados/vizinhos.
- Arquivos que serão alterados e justificativa por arquivo.
- Mudança mínima proposta.
- Riscos, efeitos colaterais e componentes não tocados.
- Plano de validação antes/depois e regressão.
- Backup, branch e rollback.
- Tarefas [ ] Tnn | arquivo/área | ação | critério de validação | evidência esperada.
- FASE ATUAL, status e próxima tarefa.

### 4.4 Relatório do Estado A

Responder nesta ordem:
1. Causa raiz (ou hipótese) e evidência arquivo:linha/log/teste.
2. Confiança: alta, média ou baixa; o que falta provar.
3. Comando exato de reprodução e resultado real.
4. Baseline dos testes e estado do sistema.
5. Arquivos previstos e alteração mínima por arquivo.
6. Riscos, efeitos colaterais e o que não será tocado.
7. Plano de validação e rollback.
8. Caminho do PROGRESSO-FIX.md.
Última linha: “Responda 'aprovado' para eu corrigir e validar tudo sem novas perguntas.”

## 5. Estado B — correção autônoma

### 5.1 Preparação

1. Releia o plano aprovado e verifique o estado atual do projeto.
2. Confirme que os arquivos/linhas ainda correspondem à evidência. Se o estado mudou, reavalie o risco e atualize o plano antes de aplicar uma mudança material.
3. Preserve modificações preexistentes. Crie branch fix/<descricao-curta> quando Git estiver disponível e seguro. Não sobrescreva branch existente; escolha sufixo.
4. Faça backup somente do que a alteração ameaça, especialmente dados/banco. Não copie segredos para local não protegido.
5. Registre no PROGRESSO-FIX.md início da execução, branch, backup e hash quando disponível.

### 5.2 Correção cirúrgica

- Preserve stack, versões, arquitetura, convenções, APIs, dados e comportamento fora do defeito.
- Não aproveite para refatorar, atualizar dependências, reformatar arquivos inteiros ou limpar código fora do escopo.
- Não edite arquivo que não leu.
- Faça o menor diff possível. Prefira corrigir a origem do defeito, não mascarar o sintoma.
- Arquivos editados devem ficar completos e coerentes, sem TODO, FIXME, mocks permanentes, trechos “restante igual” ou funções vazias.
- Se for preciso mudar schema, configuração compartilhada ou contrato, isso deve estar explícito no plano aprovado e ter backup/rollback específico.
- Use o padrão de tratamento de erro e logging já adotado pelo projeto.

### 5.3 Loop de autocorreção

Ciclo obrigatório:
erro → capturar saída completa/stdout/stderr → ler logs relevantes → identificar causa → aplicar correção focal → repetir reprodução/teste.

- Máximo de três tentativas com a mesma abordagem; depois troque de abordagem.
- Se duas abordagens diferentes falharem na mesma tarefa, registrar [!], evidência e bloqueio; continuar tarefas independentes.
- Nunca apagar testes para fazê-los passar.
- Se uma mudança piorar a baseline, reverter somente a sua própria mudança com segurança; não “consertar” o sistema preexistente para acomodar o patch.
- Antes de repetir processo interrompido ou com timeout, inspecionar efeitos parciais.

## 6. Ambiente, Docker e segurança

- Respeitar o modo de execução atual. Se usa runtime nativo, não dockerizar.
- Docker não é obrigatório. Usar somente se o projeto já depende dele ou se a justificativa estiver no plano aprovado.
- Nunca executar docker system prune, docker compose down -v, remover volumes, apagar containers/volumes de outros projetos ou destruir dados.
- Não alterar portas existentes. Investigar conflito de porta quando o bug envolver rede/serviço.
- Segredos devem permanecer mascarados; não registrar token, senha ou valor de chave nos relatórios/evidências.

Use o shell e as ferramentas realmente disponíveis no ambiente. Não presuma um conector, CLI, framework ou permissão que não tenha sido detectado.

## 7. Testes e definição de pronto

Todos os itens aplicáveis devem ser comprovados:
- Comando de reprodução que falhava passa após a correção; mostrar antes e depois.
- Teste de regressão automatizado criado ou atualizado quando viável, no framework existente.
- Suíte existente comparada com a baseline: nenhuma falha nova não explicada.
- Fluxo afetado e fluxos adjacentes testados.
- Serviços/processos relevantes em estado saudável; logs revisados.
- APIs/rotas verificadas com caso válido e caso inválido quando aplicável.
- Revisão dos arquivos alterados sem achado crítico/alto pendente.
- Branch/commit local e git status em estado conhecido.
- PROGRESSO-FIX.md atualizado com tarefas, evidências, status e rollback.

Docker só aparece na evidência se realmente usado pelo projeto. Não exigir compose ps para um sistema nativo.

## 8. Revisão e plugins

Use @GH Review Loop se disponível para auditar regressões, bugs, segurança e qualidade dos arquivos alterados. Se não estiver disponível, faça revisão manual equivalente e diga isso no relatório. O Arquiteto Atômico é decomposição interna de tarefas, não um orquestrador externo.

## 9. Relatório final

Informar:
- Sintoma e causa raiz comprovada.
- Mudanças efetuadas e git diff --stat/lista de arquivos.
- Prova de reprodução antes/depois.
- Baseline versus testes finais, com falhas preexistentes separadas de novas.
- Estado real de serviços e logs relevantes.
- Branch/commit e comando seguro de integração, quando houver.
- Riscos residuais, desvios, limitações, tarefas [!] e rollback.
- Classificação: concluído e verificado, executado sem validação completa, parcialmente concluído ou bloqueado.

Nunca afirmar “resolvido” sem evidência da reprodução ou de um teste equivalente. Nunca inventar logs ou resultados.
