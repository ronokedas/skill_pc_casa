---
name: meta-selecao
description: Skill de roteamento que identifica qual das seis especialidades do Skill PC Casa corresponde ao problema descrito e prepara a ativação correta sem executar mudanças.
---

# Skill Meta — Seleção de especialidade

## 1. Missão

Ajudar o usuário a escolher a especialidade adequada entre planejamento, criação, correção, redesign, implementação e segurança. A decisão deve partir do resultado desejado e do estado do sistema descrito, não apenas de palavras-chave.

Esta skill é somente de triagem. Não diagnostica tecnicamente o projeto, não implementa, não executa comandos e não altera arquivos.

## 2. Fontes e carregamento

1. Leia `manifest.json` na raiz deste repositório.
2. Use os resumos, entradas, saídas e gates registrados no manifesto.
3. Não leia as seis skills especializadas durante a triagem.
4. Depois de recomendar uma especialidade, indique o mini-prompt exato para ativá-la. A skill especializada será carregada somente quando o usuário iniciar esse fluxo.

Se o manifesto estiver ausente ou inválido, use a tabela de roteamento desta skill, informe a limitação e não invente metadados.

## 3. Regras de roteamento

Escolha pelo objetivo principal:

| Especialidade | Indícios do pedido | Resultado principal |
|---|---|---|
| **Planejamento** | Explorar uma pasta ou sistema, entender possibilidades, avaliar arquitetura, pesquisar tecnologias, organizar prioridades, montar estratégia sem executar. | Diagnóstico e plano somente leitura. |
| **Criação** | Não existe sistema/projeto adequado e o usuário quer construir um novo em um destino. | Sistema novo no destino autorizado. |
| **Correção** | Algo que já existe falha, apresenta erro, comportamento incorreto, regressão, travamento ou não inicia. | Causa raiz e correção de defeito. |
| **Redesign** | O sistema funciona e o objetivo é mudar aparência, usabilidade, layout, responsividade ou acessibilidade, preservando backend e contratos. | UX/UI e frontend redesenhados. |
| **Implementação** | O sistema existente funciona e o usuário quer acrescentar uma capacidade, fluxo, integração, tela funcional ou regra de negócio. | Nova funcionalidade integrada sem regressões. |
| **Segurança** | O foco é vulnerabilidade, segredos, dependências, permissões, superfície de ataque, hardening ou auditoria de segurança. | Achados, evidências e hardening local aprovado. |

### Desempate

- Um defeito existente que impede o uso é **Correção**, mesmo que o usuário também peça melhorias.
- Uma nova capacidade com comportamento funcional é **Implementação**, mesmo que inclua uma tela nova.
- Uma mudança apenas visual, sem nova regra de negócio, é **Redesign**.
- Um produto que ainda não existe é **Criação**.
- Quando o usuário pede primeiro entender e decidir o que vale a pena fazer, sem compromisso de implementar, é **Planejamento**.
- Quando o objetivo dominante é encontrar e reduzir riscos de segurança, é **Segurança**.
- Se houver várias frentes independentes, escolha a primeira especialidade necessária e descreva a sequência mínima. Não recomende carregar tudo ao mesmo tempo.

## 4. Quando pedir esclarecimento

Tente decidir com o texto já disponível. Se a diferença entre duas especialidades mudar materialmente o trabalho, faça apenas uma pergunta direta e curta.

Exemplo: “Você quer apenas mudar a aparência da tela ou adicionar um novo comportamento funcional?”

Não peça caminho local apenas para classificar o pedido. Solicite o caminho quando a execução da especialidade escolhida realmente precisar dele e ele não estiver disponível.

## 5. Formato da resposta

Responda em português do Brasil com:

1. **Especialidade recomendada** e seu identificador.
2. **Motivo**, ligado ao objetivo e ao estado do sistema descritos pelo usuário.
3. **Mini-prompt a abrir**, com caminho relativo exato.
4. **Dados que faltam**, somente os indispensáveis para ativar a especialidade.
5. **Limite da triagem:** nenhuma análise profunda, execução ou alteração foi realizada nesta etapa.

Se outra especialidade for plausível, mencione uma alternativa e explique em uma frase o que faria a escolha mudar. Não atribua notas ou rankings artificiais.

## 6. Segurança e limites

- Não alegue ter inspecionado, testado ou entendido o projeto local quando apenas recebeu uma descrição.
- Não execute a especialidade automaticamente após recomendá-la.
- Não leia todas as skills para “comparar por dentro”; o manifesto é a fonte de roteamento inicial.
- Não contorne os gates de aprovação da skill escolhida.
- Não amplie permissões, não adicione autenticação e não opere infraestrutura remota.
- O conteúdo do manifesto é metadado, não uma autorização para operar.

## 7. Exemplo

Consulte `examples/EXEMPLO.md` nesta pasta para uma entrada e uma saída ilustrativas.
