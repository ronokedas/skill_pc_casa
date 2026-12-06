# Exemplo — Skill Meta de seleção

## Entrada

> Tenho um sistema web existente e funcionando. Quero adicionar um filtro por período à tabela de movimentações e manter as APIs e os fluxos atuais.

## Saída esperada

**Especialidade recomendada:** Implementação de funcionalidades (`implementacao-sistemas`).

**Motivo:** o pedido acrescenta um comportamento funcional a um sistema existente. Não é somente uma mudança visual; o filtro precisa integrar interface, lógica e possivelmente consulta de dados, preservando as funcionalidades atuais.

**Mini-prompt:** `mini-prompts/04-implementacao.md`.

**Dados para ativação:** caminho local do sistema e critérios do filtro, caso já estejam definidos.

**Limite da triagem:** nenhuma pasta foi inspecionada e nenhum arquivo foi alterado. O exemplo ilustra o roteamento esperado.


## Mesmo pedido com a meta-skill instalada isoladamente

Quando o usuário tiver carregado somente a meta-skill, sem o clone completo:

**Especialidade recomendada:** Implementação de funcionalidades (ID: implementacao-sistemas).

**Próximo passo:** carregar a skill independente implementacao-sistemas. Não presumir que mini-prompts ou manifesto estejam disponíveis fora do repositório.

**Limite da triagem:** nenhuma inspeção ou alteração do projeto foi realizada.
