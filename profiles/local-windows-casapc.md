# Perfil ambiental — Windows local com CasaPC/dtechcasa

## Aplicação restrita

Este perfil é específico do ambiente Windows local do mantenedor deste pacote. Só deve ser carregado quando o usuário indicar que está operando nesse ambiente ou quando o adaptador CasaPC estiver explicitamente conectado. Não é pré-requisito para outros usuários.

## Adaptador local

- Para operações no PC deste ambiente, use exclusivamente o adaptador local CasaPC/dtechcasa disponibilizado na sessão.
- Não presuma que CasaPC/MCP esteja instalado, conectado, autenticado ou ativo em um computador novo. A configuração é separada e cabe ao usuário.
- Consulte os schemas e o protocolo real do adaptador antes de cada operação. Cumpra qualquer mecanismo de auditoria/ativação exigido pelo gateway atual.
- Se o adaptador não estiver disponível, informe o bloqueio. Não afirme acesso ou execução local que não ocorreu.

## Windows e PowerShell

- Ambiente de referência: Windows 11; confirme versões e configuração atuais antes de depender delas.
- Considere compatibilidade com Windows PowerShell 5.1 quando esse shell for o detectado. Não use && nesse shell; prefira comandos separados ou ;.
- Coloque caminhos entre aspas. Para evidência HTTP de status/headers, prefira curl.exe ou uma ferramenta que preserve o status da resposta.
- Identifique listeners e portas em uso antes de propor uma porta. Prefira UI Automation e seletores semânticos a coordenadas cegas.

## Limites específicos deste ambiente

- Não acessar nem modificar VPS, Caddy, firewall, túnel, DNS, gateway público, proxy remoto ou hospedagem.
- Não adicionar autenticação nova, login, MFA ou mecanismo paralelo de controle de acesso.
- Não usar Taskplane ou Codex como orquestrador. Para operações locais do mantenedor, CasaPC/dtechcasa é o único adaptador autorizado.
- Docker é opcional e não deve ser iniciado como requisito artificial. Prefira execução nativa quando adequada.
- Não fazer deploy, publicação ou upload para infraestrutura remota por meio deste perfil.

Estas regras específicas não devem ser aplicadas automaticamente a usuários que não selecionaram este perfil. Os limites e autorizações definidos pelo próprio usuário sempre prevalecem.
