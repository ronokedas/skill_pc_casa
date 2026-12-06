# Compatibilidade com Claude Skills

Este repositório mantém cada especialidade no formato nativo de diretório de skill: uma pasta com SKILL.md, frontmatter YAML contendo name e description e recursos opcionais em subpastas. As descrições de ativação têm até 200 caracteres, um limite conservador para compatibilidade com o fluxo de upload documentado pelo Claude.

## Claude Code

Para uso no escopo de um projeto, copie somente a pasta da skill desejada para .claude/skills/ dentro do projeto:

~~~powershell
New-Item -ItemType Directory -Force .claude\skills
Copy-Item -Recurse .\skills\correcao-sistemas .\.claude\skills\correcao-sistemas
~~~

Para uso pessoal em seus projetos, copie a pasta para ~/.claude/skills/:

~~~powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills"
Copy-Item -Recurse .\skills\correcao-sistemas "$HOME\.claude\skills\correcao-sistemas"
~~~

Substitua correcao-sistemas pela pasta da especialidade escolhida. Não copie o repositório inteiro para uma pasta de skill. Mantenha SKILL.md no nível raiz da pasta individual. Faça backup de uma pasta de destino antes de substituir uma versão existente.

## Claude.ai — upload de uma skill personalizada

O fluxo de upload recebe um ZIP de uma skill por vez. O repositório inclui um empacotador que gera um ZIP separado para cada pasta, mantendo o diretório da skill como raiz interna:

~~~bash
python tools/package_claude_skills.py --output-dir dist/claude-skills
~~~

O resultado contém sete arquivos ZIP, um por especialidade. Cada arquivo contém somente a pasta da skill escolhida e seus recursos. O script não faz upload nem ativa skills na conta.

Confira o conteúdo do ZIP antes do upload: ele deve conter, por exemplo, correcao-sistemas/SKILL.md e os recursos dessa pasta, e não README.md, manifest.json ou outras especialidades na raiz.

Depois, abra a área de personalização de Skills no Claude, envie o ZIP e habilite a skill conforme as instruções da interface. Repita somente para as especialidades que deseja disponibilizar. Este repositório não realiza o upload nem ativa skills na conta.

## Outros agentes e uso manual

Agentes que suportem o formato nativo SKILL.md podem carregar a pasta individual conforme o mecanismo de descoberta do próprio produto. Para plataformas sem carregamento nativo, use os mini-prompts em mini-prompts/; eles são o fallback manual, não um requisito para Claude Code.

## Estrutura e limites

- As sete pastas em skills/ são independentes; cada uma contém seu SKILL.md e exemplo.
- A skill meta-selecao funciona com sua matriz interna quando manifest.json não estiver acessível. Com o repositório completo, consulta o manifesto como catálogo adicional.
- manifest.json, README.md, QUICKSTART.md e profiles/ descrevem o pacote completo, mas não são necessários para carregar uma skill individual.
- O perfil local-windows-casapc.md é específico do mantenedor e nunca deve ser carregado automaticamente por terceiros.
- As instruções de uma skill não concedem acesso a ferramentas, arquivos, contas ou infraestrutura.

## Documentação oficial

- Criar e enviar Custom Skills no Claude: https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
- Visão geral de Agent Skills na plataforma Claude: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Skills no Claude Code: https://docs.anthropic.com/en/docs/claude-code/skills
