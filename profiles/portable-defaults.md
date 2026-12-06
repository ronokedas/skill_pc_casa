# Perfil ambiental — Padrões portáveis

## Aplicação

Este perfil é o padrão para usuários e ambientes que não selecionaram um adaptador específico. Ele complementa as seis especialidades sem substituir seus gates e critérios de qualidade.

## Ferramentas e permissões

- Use somente ferramentas, shell, APIs e conectores realmente disponíveis e autorizados.
- Descubra sistema operacional, runtime, diretório de trabalho, comandos e permissões antes de executar.
- Não presuma instalação de dependências, credenciais ou acesso administrativo.
- Adapte sintaxe e comandos ao ambiente detectado; mantenha as instruções da especialidade independentes do fornecedor da ferramenta.
- Não alegue que abriu, executou, conectou ou testou algo sem evidência observável.

## Docker e runtime

Docker não é uma exigência do pacote. Prefira manter o runtime e o modo de execução já adotados pelo projeto quando forem adequados, pois trocar o ambiente sem necessidade adiciona dependências, consumo de recursos, operações e pontos de falha.

Use containers quando já fizerem parte do projeto, quando o usuário solicitar ou quando houver benefício técnico concreto (por exemplo, isolamento ou reprodução consistente). Explique o motivo, o impacto, os recursos necessários e a alternativa nativa. Não altere containers, volumes ou serviços de outros projetos.

## Autenticação e autorização

Preserve os mecanismos existentes. Não crie um segundo login, provedor ou sistema paralelo por conveniência. Um mecanismo novo pode ser necessário quando estiver no requisito do usuário ou quando um risco demonstrado exigir um controle que hoje não existe. Nesse caso, documente ameaça, opções, impacto sobre usuários/dados, migração e recuperação e obtenha aprovação explícita antes de implementar.

## Infraestrutura externa

Operações em produção, nuvem, hospedagem, redes externas ou sistemas de terceiros exigem autorização explícita e escopo específico. Inclua backup, rollback e validação. Não publique nem envie artefatos externamente sem pedido claro.
