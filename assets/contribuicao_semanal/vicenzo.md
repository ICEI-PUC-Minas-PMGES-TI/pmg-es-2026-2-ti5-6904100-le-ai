# Sprint 2

### Semana 2 (19/08 - 25/08)

Realizado documentação inicial do projeto
Realizado nome no README

### Semana 3 (26/08 - 01/09)

Realizado atualização de coerência
Realizado início do plano de desenvolvimento
Realizado possível DER
Realizado atualização de consistência e DER
Realizado continuação plano de desenvolvimento e início prompts de design
Realizado finalização plano do período-3
Realizado mudança de requisito de histórico de leitura

# Sprint 3

### Semana 1 (01/09 - 08/09)

Realizado v1 das telas do período-0
Realizado v1 das telas do período-1
Realizado v2 das telas, logo do projeto e imagens
Realizado apresentação visão de produto
Realizado decisão de stack de microsserviços fechada
Realizado arquivo tokens.json

### Semana 2 (09/09 - 15/09)

Realizado Dockerfile dos serviços Spring (identidade, social)
Realizado render.yaml (blueprint DES)
Realizado registro do DES no ar (Render + Neon)
Realizado URL por serviço e remoção da branch por dev no Neon
Realizado scaffolding dos microsserviços acervo e leitura (NestJS)
Realizado TLS explícito no Pool pg e erro real no health (Neon)
Realizado log da causa real do erro de banco e devolve health genérico
Realizado instalação devDependencies no build do render.yaml
Realizado DERs atualizados e conclusão de pendências
Realizado telas atualizadas após o fechamento de pendências

# Sprint 4

### Semana 1 (16/09 - 22/09)

Realizado modelo físico do DER aplicado no Neon (59 tabelas e 9 views, PR #39)
Realizado DATABASE_USERNAME e DATABASE_PASSWORD nos serviços Spring do render.yaml (PR #40)
Realizado atualização da P0-MSG e suas implicações
Realizado carga inicial do dump OpenLibrary com normalização e assuntos (F-ACV-INGESTAO)
Realizado cadastro, edição e consulta autorizada de livro pessoal no acervo (F-ACV-CADASTRO)
Realizado importação de livro oficial por ISBN com outbox transacional
Realizado autenticação, idempotência e erro de negócio no serviço acervo
Realizado busca externa resiliente da importação por ISBN
Realizado prompts de tela de F-ACV-CADASTRO
Realizado prompts de tela do período 1 de F-AUT, F-PERFIL, F-FEED e F-NOT
Realizado telas faltantes do período 1
Realizado registro do dono e do estado real de F-ACV-INGESTAO e F-ACV-CADASTRO
Realizado consumidor de livro.importacao_solicitada no runtime AMQP
Realizado correção do handler de mensageria recebendo o tx do recibo nos consumidores Nest
Realizado replay idempotente de editar, excluir e reprocessar no acervo
Realizado testes de integração do acervo com Postgres real, seed RNF-TST-08 e CI
Realizado testes de integração de 401, 429, 503 e perfil privado na RN-15
Realizado teste da carga da amostra da ingestão contra Postgres real
Realizado ajuste da OpenLibrary real (redirect e autor pela obra)
Realizado herança do primeiro autor da obra em edição sem autor na ingestão
Realizado cliente HTTP do mobile com Idempotency-Key, retentativa e erro rico
Realizado telas mobile de cadastro por ISBN e de livro pessoal
Realizado telas web de F-ACV-CADASTRO com cliente HTTP idempotente
Realizado protótipos HTML de F-ACV-CADASTRO
Realizado AMQP_ENABLED=true nos quatro serviços do render.yaml
Realizado preset unsigned leai_capas no .env.example do mobile
Realizado atualização de F-ACV-CADASTRO e F-ACV-INGESTAO com o estado de 22/09

### Semana 2 (23/09 - 29/09)

Realizado correções do aceite de 23/09 em F-ACV-CADASTRO e F-ACV-INGESTAO (acervo, ingestão, web e mobile)
Realizado correções do teste de 23/09 à noite: fontes de metadados que se completam e modo escuro na web
Realizado GOOGLE_BOOKS_API_KEY no leai-acervo
Realizado dono { nome, avatarUrl } no detalhe do livro pessoal
Realizado componentes de F-ACV-CADASTRO no documento de design
Realizado Thriller como assunto próprio e autobiografia em Biografia na ingestão (31 assuntos curados)
Realizado registro da carga real do acervo (~11k livros) e RNF-DES-04
Realizado merge de F-ACV-CADASTRO e F-ACV-INGESTAO em desenvolvimento (PR #41)
Realizado alocação dos donos das features conforme as issues do GitHub, com os donos de P0-MSG, P0-DS e P0-INFRA
Realizado correção do título e da limpeza do fluxo ao salvar livro pessoal (web e mobile)
Realizado regra do protótipo renderizado como fonte visual da implementação
Realizado CI sem build em mudança só de markdown
Realizado correção da logo cortada no mobile
Realizado entrega de F-ACV-INGESTAO e F-ACV-CADASTRO (em revisão)
Realizado ícone do app e nome "Lê Aí" no launcher e favicon na web
Realizado curtida otimista no feed da web e do app
Realizado ajustes de interface no mobile em notificações, comentários, respostas, sheet de nota e sino do header
Realizado título "Privacidade" na política de privacidade no celular
Realizado personas e diagramas renderizados, com correção da persona 4
Realizado alteração do público-alvo de 18-30 anos para 18 anos ou mais
Realizado nova imagem da mulher saindo
Realizado prompts de design do período 2 (lotes 1, 2, 3 e 5)
Realizado protótipos do período 2 (lotes 1 a 7)
Realizado atualização da documentação sobre o fechamento do Período 1

# Sprint 5

### Semana 1 (30/09 - 06/10)

Realizado merge do fechamento do Período 1 na main (PR #45)
Realizado contrato OpenAPI da F-ACV-DESCOBERTA publicado antes da implementação
Realizado migration 0005 da F-ACV-DESCOBERTA, aplicada no banco de dev
Realizado filtros avançados na busca de livros do acervo (RF-ACV-03)
Realizado páginas de autor, editora e série no acervo, com editora e série na página do livro (RF-ACV-10/11/12)
Realizado biografia do autor na importação por ISBN e subcomando de biografias na ingestão (RF-ACV-10)

### Semana 2 (07/10 - 20/10)

Realizado filtros e páginas de autor, editora e série na web, com ajustes de layout do Descobrir e bloco de filtros recolhível (F-ACV-DESCOBERTA)
Realizado filtros e páginas de autor, editora e série no app (F-ACV-DESCOBERTA)
Realizado merge da F-ACV-DESCOBERTA na desenvolvimento com o CI verde e conferência no emulador
Realizado carga das biografias de autores em dev e em DES
Realizado chave de autor unificada com normalização NFC e subcomando para unificar autores, editoras e séries duplicados, aplicado em dev e em DES
Realizado correções de dependências do front, do acervo e do leitura pelo npm audit
Realizado sequência diária de leitura no leitura, com consumidor de métricas, e no Meu perfil do app (F-GAM)
Realizado desafios de leitura no leitura: domínio de janelas e alvo, CRUD, recálculo pelo consumidor de métricas e pela exclusão de progresso, com testes de integração e contrato OpenAPI (F-DSF)
Realizado desafios no app: bloco no Meu perfil, tela de desafios com menu de ações, criar e editar desafio (F-DSF)
Realizado correções da revisão do PR #49: troca de fuso na edição, trava ao excluir desafio, chave de idempotência com o fuso, acessibilidade e recálculo só das janelas alcançadas
Realizado teste manual da F-GAM e da F-DSF no emulador e merge do PR #49
Realizado estatísticas de leitura no leitura: baldes mensais (migration 0006), consulta com gráficos e perfil, backfill e recomposição pelo consumidor de métricas, com testes (F-STA)
Realizado painel de estatísticas com gráficos e visão em tabela e bloco Estatísticas do ano no perfil, na web e no app (F-STA)
Realizado perfil privado e deixar de seguir citando listas e estatísticas (RN-08)
Realizado filtro da Estante compartilhado no app, com acessibilidade para leitor de tela
Realizado correções da revisão do PR #53 e merge da F-STA na desenvolvimento

### Semana 3 (21/10 - 27/10)

Realizado revisão e merge do design do Período 3 (PR #54)

### Semana 4 (28/10 - 03/11)

Realizado merge do fechamento do Período 2 na main (PR #58)
Realizado correção das duas falhas do CI depois do merge do Período 2: seed do identidade conferindo o delta do outbox e dependências do leitura pelo npm audit (PR #59)
Realizado correção do APK de DES, que passou a alcançar os serviços do Render (PR #60)
Realizado release v0.2.1 com o APK corrigido

# Sprint 6

### Semana 1 (04/11 - 10/11)

Realizado histórico de janelas encerradas dos desafios no leitura (F-DSF-OPC)
Realizado tela de histórico do desafio no app, testada no emulador Android (F-DSF-OPC)
Realizado PR #64 da F-DSF-OPC para a desenvolvimento

### Semana 2 (11/11 - 17/11)

Realizado revisão e merge do plano de testes das funcionalidades desejáveis (PR #66)

### Semana 3 (18/11 - 24/11)

Realizado contrato do evento lembrete.sequencia e rotas do calendário e do job (F-GAM-OPC)
Realizado calendário da sequência e job do lembrete no leitura (F-GAM-OPC)
Realizado notificação LEMBRETE_SEQUENCIA no social a partir do evento lembrete.sequencia
Realizado calendário da sequência e lembrete na lista de notificações e no push do app (F-GAM-OPC)
Realizado agendador diário do lembrete de sequência no CI
Realizado contadores do Meu perfil no app acompanhando o canal de tempo real
Realizado F-GAM-OPC no plano de testes e estado real do push nas features
Realizado roteiro do deploy na main e merge da F-GAM-OPC (PR #69)
Realizado revisão do PR #68 (F-REC-ALG) com as correções no social, na web e no app, migration 0007 aplicada em dev e merge na desenvolvimento
Realizado merge do fechamento do Período 3 na main (PR #70), validação do push e do lembrete em DES e release v0.3.0

### Semana 4 (25/11 - 01/12)

Realizado relatório de contribuição semanal de todas as sprints, padronizado com o calendário dos outros integrantes
