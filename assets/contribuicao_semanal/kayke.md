# Sprint 3

### Semana 2 (09/09 - 15/09)

- Estruturação inicial do frontend web (Vue, Vite e Tailwind) com aplicação do design system
- Pipelines de CI no GitHub Actions para o frontend, os quatro backends e o mobile

# Sprint 4

### Semana 1 (16/09 - 22/09)

- Configuração do envio de e-mails no serviço de identidade, usando o Brevo como provedor

### Semana 2 (23/09 - 29/09)

- Implementação do feed social (F-FEED) no backend, com segurança JWT, rate limiting, curtidas, comentários e consumo de eventos de atividade
- Telas do feed na web e no mobile, com curtir, comentar e nota da resenha
- Implementação das notificações in-app (F-NOT) no backend, com tela de notificações e badge no sino no mobile
- Correções de integração no serviço social (CORS, banco e eventos) e na mensageria (RabbitMQ)
- Atualização da documentação e dos contratos da API das funcionalidades entregues

# Sprint 5

### Semana 1 (30/09 - 06/10)

- Implementação de edição, exclusão e menções-link em comentários (F-SOCIAL-2) no serviço social, na web e no mobile, com notificação de menção e atualização do contrato OpenAPI
- Implementação das notificações em tempo real via SSE (F-NOT-2) no serviço social e no mobile, com correções de outbox, `citext` e layout de comentários
- Implementação da recomendação de livros entre leitores (F-REC-P2P) no serviço social (envio, descarte, remoção ao estantar e notificação), na web e no mobile, com atualização de contratos e documentação
- Correção de vulnerabilidades altas via `npm audit`

### Semana 2 (07/10 - 20/10)

- Alinhamento do contrato OpenAPI de `F-REC-P2P` em `social.yaml` e integração da feature na branch `desenvolvimento` (PR #52)
- Ajustes de usabilidade e acessibilidade no mobile e na web (botão Recomendar na página do livro, menu de ações no Descobrir, link "Ler resenha" e `Semantics` no feed e recomendações)
- Validação de `F-REC-P2P` em ambiente de desenvolvimento e DES, com registro de divergências na documentação

# Sprint 6

### Semana 1 (04/11 - 10/11)

- Implementação de preferências de notificação, registro de dispositivos e envio de push FCM (F-NOT-OPC) no serviço social e no contrato OpenAPI
- Implementação da tela de preferências de notificação, integração com FCM e abertura do app pela notificação no mobile, com testes automatizados e correções de revogação e concorrência
- Alinhamento da documentação do orquestador e das features para `F-NOT-OPC`

### Semana 2 (11/11 - 17/11)

- Finalização do push FCM com configuração de `applicationId`, guia de ativação e isolamento de testes no serviço social
- Validação de `F-NOT-OPC` em Postgres e mobile em ambiente local, com merge na branch `desenvolvimento` (PR #65)
