# Skill PC Casa v1.2.0

## Destaques

- Frontmatter nativo para skills, com descrições acionáveis e concisas em cada uma das sete pastas.
- Compatibilidade documentada com Claude Code e Claude.ai, além do fallback por mini-prompts para outros agentes.
- Empacotador incluído para gerar um ZIP isolado por skill; a release contém os sete arquivos prontos para upload individual.
- Perfil portável separado do perfil opcional Windows/CasaPC do mantenedor.
- Regras Docker e autenticação explicadas como padrões com exceções justificadas, não como limitações universais.
- README encurtado, Quickstart, manifesto e exemplos atualizados.
- Validador automatizado com testes de metadados, dependências, critérios de pronto, portabilidade e estrutura dos ZIPs.

## Validação

O comando python tests/validate_package.py foi executado e passou em 163 verificações estruturais e de empacotamento.

Isso não substitui testes de uso real de um agente Claude em um projeto de cliente. Os exemplos permanecem ilustrativos e o relatório de testes declara esses limites.
