# Skill PC Casa

Pacote de sete skills de engenharia de software para agentes de IA: seis especialidades e uma skill meta de seleção.

## Escolha uma especialidade

| Necessidade | Skill | Prompt manual |
|---|---|---|
| Entender e planejar sem implementar | [Planejamento](skills/planejamento-sistemas/SKILL.md) | [00](mini-prompts/00-planejamento.md) |
| Criar sistema novo | [Criação](skills/criacao-sistemas/SKILL.md) | [01](mini-prompts/01-criacao.md) |
| Corrigir defeito | [Correção](skills/correcao-sistemas/SKILL.md) | [02](mini-prompts/02-correcao.md) |
| Modernizar interface | [Redesign](skills/redesign-sistemas/SKILL.md) | [03](mini-prompts/03-redesign.md) |
| Adicionar funcionalidade | [Implementação](skills/implementacao-sistemas/SKILL.md) | [04](mini-prompts/04-implementacao.md) |
| Auditar segurança | [Segurança](skills/seguranca-auditoria/SKILL.md) | [05](mini-prompts/05-seguranca.md) |
| Não sabe qual escolher | [Meta-seleção](skills/meta-selecao/SKILL.md) | [06](mini-prompts/06-selecao.md) |

## Começar

- [Guia rápido](QUICKSTART.md)
- [Notas da versão](RELEASE-NOTES.md)
- [Instalar em Claude Code e Claude.ai](CLAUDE-COMPATIBILITY.md)
- [Manifesto](manifest.json)
- [Perfis ambientais](profiles/)
- [Empacotador para Claude.ai](tools/package_claude_skills.py)
- [Validador](tests/validate_package.py) e [resultado de testes](TEST-RESULTS.md)
- [Licença MIT](LICENSE)

As skills individuais são independentes e podem ser carregadas sem o manifesto. O manifesto e os perfis complementam o uso do repositório completo. Os exemplos são ilustrativos; o relatório separa validação estrutural de execução real em projetos.

O pacote não instala ferramentas nem concede acesso. Escolha um perfil ambiental apenas quando ele corresponder ao ambiente real.

Copyright (c) 2026 Rosano Silva De Souza.
