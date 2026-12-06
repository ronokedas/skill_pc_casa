# Guia rápido — Skill PC Casa

## 1. Obter o pacote

~~~bash
git clone https://github.com/ronokedas/skill_pc_casa.git
cd skill_pc_casa
~~~

Para atualizar um clone existente:

~~~bash
git -C "<caminho-do-clone>" pull
~~~

## 2. Preparar o agente

Use um agente capaz de ler arquivos locais do repositório. O pacote não instala ferramentas, concede permissões, configura credenciais nem habilita integrações automaticamente.

Para carregar skills nativamente no Claude, siga CLAUDE-COMPATIBILITY.md. Cada pasta skills/<id>/ é uma skill independente. Para Claude.ai, gere ZIPs individuais com tools/package_claude_skills.py. Para agentes sem carregamento nativo, use os mini-prompts como fallback.

profiles/portable-defaults.md contém orientações gerais para o fluxo manual com o repositório completo. profiles/local-windows-casapc.md é específico do mantenedor e só deve ser carregado se esse ambiente tiver sido selecionado explicitamente.

## 3. Escolher

Se não souber qual usar, comece por mini-prompts/06-selecao.md. A skill meta tem uma matriz própria e também consulta manifest.json quando o repositório completo está disponível.

| Pedido | Mini-prompt |
|---|---|
| Planejar sem implementar | 00-planejamento.md |
| Criar sistema novo | 01-criacao.md |
| Corrigir defeito | 02-correcao.md |
| Redesenhar interface | 03-redesign.md |
| Acrescentar funcionalidade | 04-implementacao.md |
| Auditar segurança | 05-seguranca.md |

Substitua [CAMINHO_LOCAL_DO_REPOSITORIO] pelo caminho real do clone e preencha os campos.

## 4. Gates de execução

- Especialidades de execução começam no Estado A: reconhecimento, diagnóstico, baseline e plano.
- O Estado B começa somente após a aprovação explícita prevista na skill.
- Planejamento é somente leitura. aprovado gera apenas um prompt de execução; não executa o plano.
- Aprovação não amplia escopo nem autoriza operações destrutivas/externas não previstas.
- Docker é opcional; preserve o runtime adequado. Use containers somente se já fizerem parte do projeto, forem solicitados ou houver benefício concreto explicado.
- Preserve autenticação existente. Um mecanismo novo exige requisito ou risco demonstrado, justificativa, plano de migração e aprovação específica.
- Nunca invente execução, logs, resultados ou testes.

## 5. Validar o pacote

Com Python 3.9 ou superior e sem dependências externas:

~~~bash
python tests/validate_package.py
~~~

O validador confere manifesto, frontmatter, gatilhos, limites de metadados, caminhos, dependências, exemplos, critérios de pronto, perfis e portabilidade. Ele não executa as skills em projetos reais nem avalia sessões de agentes em produção. Consulte TEST-RESULTS.md.
