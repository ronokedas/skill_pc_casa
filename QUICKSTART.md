# Guia rápido — Skill PC Casa

Este guia leva do clone à primeira utilização. O pacote contém seis especialidades de engenharia e uma skill meta de seleção.

## 1. Obter o pacote

No PowerShell:

```powershell
git clone https://github.com/ronokedas/skill_pc_casa.git
Set-Location .\skill_pc_casa
```

Se o repositório já estiver clonado:

```powershell
git -C "C:\Ferramentas\skill_pc_casa" pull
```

Substitua o caminho de exemplo pelo caminho real do clone.

## 2. Preparar o ambiente de execução

As skills foram escritas para uso com um agente de IA que consiga ler arquivos locais. Para operações no Windows, configure e autorize o CasaPC/MCP separadamente, conforme a documentação do próprio ambiente.

Este repositório **não instala nem configura** CasaPC/MCP, não concede permissões e não ativa ferramentas automaticamente. Também não contém credenciais.

Antes de uma tarefa, confirme que o agente consegue ler o clone e, quando a execução local for necessária, que as ferramentas CasaPC estão disponíveis e autorizadas.

## 3. Deixe a skill meta escolher

Abra `mini-prompts/06-selecao.md`, substitua `[CAMINHO_LOCAL_DO_REPOSITORIO]` pelo caminho real e descreva o problema. A skill meta consulta `manifest.json`, recomenda uma das seis especialidades e indica o mini-prompt correspondente.

A seleção não modifica o projeto. Ela não precisa ler todas as skills especializadas.

## 4. Ative a especialidade

Depois da recomendação, abra somente o mini-prompt indicado em `mini-prompts/`. Preencha o caminho do projeto e os detalhes exigidos, então envie-o ao agente com acesso local.

Se você já sabe qual especialidade usar, pule a etapa anterior e abra diretamente:

| Necessidade | Mini-prompt |
|---|---|
| Diagnosticar e planejar sem implementar | `00-planejamento.md` |
| Criar um sistema novo | `01-criacao.md` |
| Corrigir um defeito existente | `02-correcao.md` |
| Redesenhar interface/frontend | `03-redesign.md` |
| Adicionar funcionalidade a sistema existente | `04-implementacao.md` |
| Auditar segurança e propor hardening | `05-seguranca.md` |

## 5. Faça o primeiro teste

Use este pedido de teste com a skill meta:

> Tenho um sistema web existente e quero adicionar um filtro por período à tabela de movimentações, preservando o backend e as funcionalidades atuais. Qual especialidade devo usar?

Resultado esperado: a skill meta deve indicar **Implementação de funcionalidades** (`implementacao-sistemas`) e apontar `mini-prompts/04-implementacao.md`. Ela deve explicar por que não é apenas redesign e não deve alterar arquivos.

Para testar uma especialidade, use o arquivo `skills/<nome>/examples/EXEMPLO.md`. A seção “Saída esperada” é um contrato ilustrativo de comportamento, não uma alegação de que o exemplo foi executado em um projeto real.

## 6. Regras essenciais

- Carregue uma única especialidade por tarefa; não carregue todas por padrão.
- Respeite o Estado A/Estado B e a aprovação explícita descrita em cada skill.
- A palavra `aprovado` não autoriza mudanças fora do escopo apresentado.
- Docker é opcional; preserve o modo nativo quando adequado.
- Não adicione autenticação nova nem opere VPS, Caddy, firewall, túnel ou infraestrutura remota.
- Diferencie evidência observada, teste executado, hipótese e item não verificado.

## 7. Arquivo de metadados

`manifest.json` descreve a versão do pacote e, para cada skill, seu identificador, versão, caminho, mini-prompt, finalidade, parâmetros de entrada, saídas, dependências e gate de aprovação. Ele é um catálogo de metadados: não é um instalador nem um gerenciador de permissões.
