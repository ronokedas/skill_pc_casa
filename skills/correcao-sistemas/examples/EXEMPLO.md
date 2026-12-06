# Exemplo — Correção de sistemas

## Entrada

> O painel em `C:\Projetos\painel` parou de abrir depois da última atualização. O terminal mostra uma exceção ao carregar a rota inicial. Identifique a causa e corrija sem mexer nos módulos que não estão relacionados.

## Saída esperada

**Estado A:** preservar o estado Git, reproduzir ou localizar a falha, capturar mensagem/stack trace sem expor segredos, seguir o fluxo da rota inicial e separar causa confirmada de hipótese. Criar `PROGRESSO-FIX.md` com baseline, evidências, causa provável, alteração mínima, risco, teste de regressão e rollback. Não aplicar a correção ainda.

**Estado B:** após a aprovação exigida, corrigir somente a causa identificada, executar teste de regressão da rota e verificar fluxos vizinhos.

*Exemplo ilustrativo; não representa uma falha reproduzida em sistema real.*
