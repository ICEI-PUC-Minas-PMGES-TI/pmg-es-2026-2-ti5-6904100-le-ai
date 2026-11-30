# Sprint 2

### Semana 3 (26/08 - 01/09)

Realizado preenchimento do CITATION.cff com metadados do projeto
Realizado ata da reunião de abertura do projeto
Realizado revisão dos documentos 1, 2 e 4 e correções na ata de abertura

# Sprint 3

### Semana 2 (09/09 - 15/09)

Realizado criação e configuração do banco de dados no Neon
Realizado criação e configuração dos projetos no Render
Realizado TAP assinado e READMEs de gerência e atas
Realizado scaffolding dos microsserviços identidade e social (Spring)
Realizado declaração de escopo e EAP
Realizado merge do PR P0-NAV na main
Realizado ata da reunião semanal de 11/09
Realizado ata de acordo do INPI assinada
Realizado avaliação heurística dos protótipos
Realizado relatórios de contribuição semanal por integrante

# Sprint 4

### Semana 2 (23/09 - 29/09)

Realizado separação dos ambientes de banco e broker (dev e DES) no plano, na arquitetura e no P0-DEPLOY
Realizado plano de implementação de F-ACV-BUSCA
Realizado busca de livros no acervo com filtro por assunto (F-ACV-BUSCA)
Realizado página do livro com sinopse sob demanda e resenhas filtradas por privacidade
Realizado Descobrir e página do livro oficial na web e no mobile
Realizado testes unitários e de integração da busca e da página do livro
Realizado plano de implementação de F-AVA
Realizado infraestrutura comum do serviço leitura (autenticação, erros, idempotência, outbox, testes de integração e CI com Postgres)
Realizado correção do common-v1 para livro sem autor, com ajuste no social
Realizado nota com meia estrela e "Sua avaliação" na página do livro (F-AVA)
Realizado editor de resenha com spoiler, contador e exclusão, na web e no mobile
Realizado resenhas no perfil com livro, nota e spoiler
Realizado contrato OpenAPI do leitura e documentação de F-AVA
Realizado configuração do JWT_SECRET do leitura no Render e teste manual de F-AVA na web e no mobile
Realizado merge de F-ACV-BUSCA e F-AVA na desenvolvimento
Realizado validação independente de F-AVA no backend, na web e no mobile, com as correções dos defeitos encontrados
Realizado validação independente de F-ACV-BUSCA nas três camadas, com teste real no banco e no broker de dev
Realizado busca palavra por palavra, relevância por título e autor e busca por ISBN-10 no acervo
Realizado correções de robustez no acervo: entradas malformadas, banco indisponível, corpo grande, token sem expiração e sinopse sem marcação
Realizado correções de paginação, falhas e acessibilidade no Descobrir e na página do livro, na web e no mobile
Realizado atualização da documentação de F-ACV-BUSCA, do contrato do acervo e dos AGENTS do acervo e do front
Realizado correção da estante no mobile, que agora recarrega quando a leitura muda em outra tela
Realizado correção da folha de registrar progresso no mobile, que passou a rolar em vez de estourar a tela
Realizado alinhamento dos sufixos h e min do tempo gasto no registro de progresso do mobile

# Sprint 5

### Semana 1 (30/09 - 06/10)

Realizado revisão do PR de fechamento do Período 1
Realizado previsões do cronograma (tarefa 7 de gerência)

### Semana 2 (07/10 - 20/10)

Realizado curtir e descurtir resenhas, com notificação de curtida (F-AVA-2)
Realizado resenha em Markdown com pré-visualização, na web e no mobile
Realizado frases e trechos dos livros, com página
Realizado atualização do handlebars no leitura e no acervo
Realizado denúncia de resenhas e comentários (F-MOD)
Realizado painel de moderação com fila, remoção, arquivamento e registro de auditoria
Realizado remoção de frases pela moderação

### Semana 3 (21/10 - 27/10)

Realizado correções da F-MOD: aviso da denúncia sobre os comentários, painel que retoma remoção não confirmada e pagina a fila
Realizado merge da F-MOD na desenvolvimento
Realizado atualização de dependências do front e do acervo pelo npm audit
Realizado plano de implementação da F-ACV-NOTA
Realizado importação da nota geral do dump do OpenLibrary e na importação por ISBN (F-ACV-NOTA)
Realizado nota geral, nota dos leitores e histograma na página do livro, na web e no mobile
Realizado cache de capas oficiais no Cloudinary, com backfill
Realizado correções das revisões do PR da F-ACV-NOTA: retentativa do Cloudinary, download de capa, recarga da nota dos leitores e histograma com texto ampliado
Realizado merge da F-ACV-NOTA na desenvolvimento
Realizado ajuste do contrato do leitura para a VIEW de notas lida pelo consumidor e pelo backfill do acervo
Realizado Documento de Arquitetura v1.8 e documentação da disciplina atualizada para o fechamento do Período 2
Realizado atualização do status das features dos Períodos 1 e 2, do plano de projeto, do design e do cabeçalho dos requisitos
Realizado orçamento do projeto e previsão do orçamento (gerência)

### Semana 4 (28/10 - 03/11)

Realizado plano de testes das funcionalidades prioritárias (versão final), com os casos ligados aos testes automatizados e os resultados do CI
Realizado atas das reuniões de 06/10, 20/10, 27/10 e 30/10

# Sprint 6

### Semana 1 (04/11 - 10/11)

Realizado validação do Período 2 em DES (F-AVA-2, F-MOD e F-ACV-NOTA) e prompt da F-MOD-OPC
Realizado plano de implementação da F-MOD-OPC, revisado em duas rodadas
Realizado suspensão e reativação de conta pela moderação no identidade e no social (F-MOD-OPC)
Realizado conta suspensa no painel de moderação, no login e no app, com o conteúdo oculto para os outros leitores
Realizado validação da F-MOD-OPC por revisores independentes, teste manual na web e no app e correção dos débitos
Realizado correções das duas rodadas de revisão do PR #61 e merge da F-MOD-OPC na desenvolvimento
Realizado migrations da F-MOD-OPC aplicadas no banco de dev e MODERACAO_TOKEN configurado no Render
Realizado plano de implementação da F-ACV-OPC, com revisão independente do plano
Realizado assuntos do conjunto curado no livro pessoal, no acervo, na web e no app (F-ACV-OPC)
Realizado recarga manual do dump do OpenLibrary sem apagar dado local, validada na amostra (F-ACV-OPC)
Realizado validação da F-ACV-OPC por revisores independentes, teste manual na web e no app e correções
Realizado revisão independente da F-ACV-OPC com as correções de acessibilidade, layout e testes da recarga, e PR #62 para a desenvolvimento
Realizado correções da revisão do PR #62 (teclado no seletor do app, chips e seletor na web) e merge da F-ACV-OPC na desenvolvimento
Realizado prompts das tarefas da Entrega 6 (plano de testes das desejáveis, testes, ATAM, telas, OpenAPI, encerramento e atas) e remoção dos planos já usados da desenvolvimento

### Semana 2 (11/11 - 17/11)

Realizado plano da E6-01 (Test Plan das funcionalidades desejáveis), com o inventário dos testes das 14 desejáveis e das opcionais e revisão independente do plano
Realizado plano de testes das funcionalidades desejáveis e das opcionais integradas: 637 casos ligados aos testes automatizados, execução do CI atualizada e lacunas com o dono de cada área
Realizado validação do plano de testes por revisores independentes e PR para a desenvolvimento
Realizado inclusão da F-DSF-OPC (histórico de janelas de desafio) no plano de testes depois do merge do PR #64: 24 casos, duas lacunas novas e execução do CI atualizada
Realizado testes das lacunas da minha área no plano de testes (E6-02): 61 casos novos em acervo, leitura, social, web, mobile e script, com RN-08 em teste unitário e a correção da recarga do dump que recriava editora unificada

### Semana 3 (18/11 - 24/11)

Realizado HTML estático dos quatro contratos OpenAPI (Redoc), com gerador de um comando, para anexo do Documento de Arquitetura
Realizado execução do CI atualizada no plano de testes depois do merge dos testes das lacunas: 4.217 testes verdes
Realizado correção da suspensão de conta: o registro e a exclusão de progresso passam a recusar conta suspensa, com teste
Realizado rascunho do relatório de encerramento e planos do ATAM em DES e das telas reais da solução
Realizado avaliação da arquitetura (ATAM) com os seis cenários medidos, cinco em DES e o de mensageria no ambiente local, com scripts, evidências e revisão independente
Realizado telas reais do sistema na seção de solução: 93 capturas da web e do app, dos Períodos 1 a 3
Realizado lista de riscos do projeto, com versão em PDF para entrega
Realizado plano de comunicação do projeto, com versão em PDF para entrega

### Semana 4 (25/11 - 01/12)

Realizado status finais das features do Período 3 e casos de teste da F-REC-ALG no plano de testes, com as lacunas L-45 a L-48
Realizado refinamento da estante: capa e título do card abrem a página do livro, na web e no app, com `livro.tipo` no leitura, testes e conferência em DES
Realizado fechamento da Sprint 6 e do Período 3, Documento de Arquitetura v1.11 e plano de testes final, com 4.489 testes verdes no CI
Realizado release final v0.4.0 no GitHub, com o APK Android
Realizado revalidação do ATAM na v0.4.0 e validação dos fluxos do Período 3 em DES pela API, com o relatório do ATAM atualizado em .docx e .pdf
Realizado revisão final dos textos para a v0.4.0: Documento de Arquitetura v1.12, documentos derivados, READMEs e sete telas novas capturadas em DES
Realizado termo de encerramento do projeto no template da disciplina, com as versões em .docx e .pdf e o gerador do .docx
Realizado atas das reuniões de 10/11, 17/11 e 24/11, com as versões em .docx e .pdf para assinatura
Realizado bloco de aprovação no termo de encerramento, com as assinaturas dos cinco integrantes, e gerador do .docx com página e linhas próprias para assinar
