<!-- Artefato de Gerência de Projetos. Template da disciplina: "Template encerramento projeto.docx"
     (quatro seções). Os números vêm do repositório em 28/11/2026: TAP nº 01, declaração de escopo,
     orçamento, plano de desenvolvimento, plano de testes (docs/9), ATAM (docs/8), releases e PRs do
     GitHub. O .docx e o .pdf são DERIVADOS deste arquivo. -->

# Gerência de Projetos de Software

## Termo de Encerramento do Projeto: Lê Ai

**Componentes da Equipe:** Vicenzo Fonseca de Mello Souza (gerente do projeto), Renato Douglas Nascimento Silva de Oliveira, Henrique Moreira Gomes de Carvalho, Kayke Emanoel de Souza Santos e Ana Luiza de Freitas Rodrigues

## 1. Objetivo do projeto

O Termo de Abertura do Projeto (TAP nº 01, aprovado na reunião de abertura de 23/08/2026) definiu como objetivo:

> "Desenvolver e colocar em produção, até 15/12/2026, um aplicativo social de leitura, mobile em Flutter, web em Vue e backend em microsserviços, com o propósito de aumentar a adesão e a constância de leitura entre jovens brasileiros."

O produto se apoia em três mecanismos que sustentam o hábito de leitura: **registro** (o leitor enxerga o que já leu), **meta** (um alvo curto e alcançável) e **pertencimento** (o leitor vê o que os amigos estão lendo). O TAP estimou 720 horas de esforço da equipe (cinco integrantes, 8 h por semana, 18 semanas), de 04/08/2026 a 15/12/2026, com custo econômico de referência de R$ 46.420,88 e desembolso de R$ 0,00, porque toda a infraestrutura usa planos gratuitos.

Em 29/09/2026, por controle de mudança, o público-alvo passou de 18 a 30 anos para leitores brasileiros com 18 anos ou mais.

## 2. Resumo do projeto

O **Lê Ai** é um aplicativo social de leitura, no modelo Skoob/Letterboxd. O produto principal é um app Android em **Flutter**, com o escopo completo; uma aplicação web em **Vue + Tailwind** cobre um subconjunto (catálogo, estante, resenhas, listas, perfil e feed). O backend tem quatro microsserviços — `identidade` e `social` em Spring (Java) e `acervo` e `leitura` em NestJS (TypeScript) — sobre um PostgreSQL único no Neon, com um schema por serviço, e mensageria RabbitMQ para os fluxos assíncronos. Tudo roda no Render, em planos gratuitos.

O trabalho foi organizado em quatro períodos; os Períodos 1 a 3 fecharam com uma release no GitHub:

- **Período 0 (fundação):** infraestrutura, integração contínua, deploy, mensageria, design system e navegação; as seis frentes foram validadas no ambiente de homologação (DES) em 22/09/2026.
- **Período 1 (10 funcionalidades prioritárias):** na `main` em 29/09/2026, release `v0.1.0`.
- **Período 2 (14 desejáveis):** na `main` em 03/11/2026, releases `v0.2.0` e `v0.2.1`.
- **Período 3 (7 opcionais):** na `main` em 24/11/2026, release `v0.3.0`. Depois, um refinamento de navegação e a **release final `v0.4.0`**, em 28/11/2026, com o APK Android.

Cada integrante foi dono de funcionalidades de ponta a ponta (banco, serviço, web e app), com um arquivo por funcionalidade registrando status, decisões e pendências. Foram 31 pull requests integrados e cerca de 850 commits na `main`. O acompanhamento usou um quadro Kanban no GitHub, reuniões semanais com ata e relatórios individuais de contribuição.

**Prazo.** Os marcos de entrega da declaração de escopo foram cumpridos nas datas: TAP e kickoff em 23/08, fechamento dos Períodos 1 e 2 em 29/09 e 03/11, congelamento de código e release do Período 3 em 24/11 e release final antes da Entrega 6 (01/12). A regra do projeto foi não mover datas: o que não coubesse seria cortado, começando pelas opcionais. Nenhuma funcionalidade precisou ser cortada, mas duas opcionais (recomendação algorítmica e calendário da sequência) só foram integradas em 24/11, depois do congelamento de funcionalidades de 17/11.

**Custo.** O desembolso foi de **R$ 0,00**: Render, Neon, CloudAMQP, Cloudinary, Brevo, Firebase e GitHub Actions foram usados nos planos gratuitos. O custo econômico de referência (R$ 46.420,88) foi acompanhado no orçamento; como a equipe não apontou horas, o custo realizado de recursos humanos repete o orçado por premissa, e não por medição.

## 3. Artefatos entregues

**Produto (release final `v0.4.0`)**

- **App Android (Flutter):** cadastro e autenticação, perfil e privacidade, busca e catálogo com cerca de 11 mil livros carregados da Open Library, livro pessoal, estante e ciclo de leitura, progresso com fila offline, notas, resenhas e frases, desafios, sequência diária com calendário, estatísticas, feed social, listas, recomendações entre leitores e por algoritmo, notificações in-app e push.
- **Aplicação web (Vue):** o subconjunto previsto no TAP, publicada em `leai-web.onrender.com`.
- **Backend:** quatro microsserviços com 135 operações HTTP documentadas em OpenAPI, 27 contratos de eventos em JSON Schema e 65 tabelas e 12 VIEWs de contrato no banco.
- **Cobertura do escopo:** os 130 requisitos funcionais (54 essenciais, 61 desejáveis e 15 opcionais), em 31 funcionalidades de produto.

**Engenharia**

- Documento de requisitos, Documento de Arquitetura de Software (versão final v1.12), Documento de Design e o documento da disciplina (`docs/`), com modelagem, protótipos de 79 telas em HTML, avaliação heurística, telas reais da solução e avaliação da arquitetura.
- **Plano de testes:** 887 casos de teste ligados a testes automatizados; 4.489 testes passando no CI, nos sete projetos, sem falha.
- **Avaliação da arquitetura (ATAM):** seis cenários avaliados, cinco deles medidos em DES (19 e 20/11/2026) e repetidos na versão final (28/11/2026), e o de mensageria com falhas forçadas medido no ambiente local; segurança e desempenho atendem, e o risco principal é o tempo de inicialização dos serviços Spring no plano gratuito.

**Gerência e processo**

- TAP nº 01 com as cinco assinaturas, Declaração de Escopo, EAP com 71 pacotes de trabalho, Matriz RACI, Orçamento, Previsões do Cronograma, Lista de Riscos (10 riscos), Plano de Comunicação e Plano de Qualidade, em `assets/gerencia/`.
- Plano de projeto com o processo de trabalho e o Definition of Done, plano de desenvolvimento por período, atas das reuniões e relatórios de contribuição semanal.

## 4. Conclusões

**Objetivo × resultado.** O objetivo do TAP foi atingido: o aplicativo social de leitura existe nas três camadas pedidas (app Flutter, web Vue e microsserviços), entrega os três mecanismos (registro, meta e pertencimento) e está no ar no Render, com a release final publicada e o APK disponível. Todo o escopo funcional entrou, sem corte, dentro das datas e sem desembolso. Ficaram ressalvas registradas: o app foi construído e validado só em Android (o build iOS ficou como resíduo do Período 0); a suspensão de conta não foi exercitada no ambiente de homologação, por falta da senha de administrador; o lembrete de sequência ainda não foi visto chegar nesse ambiente; o registro de partes interessadas não foi elaborado; e as horas da equipe não foram medidas.

**Principais contribuições.** Um produto completo e testado, com arquitetura de microsserviços de verdade (dados separados por schema e acesso só por VIEW de contrato), integração contínua em sete projetos, documentação rastreável do requisito ao teste e um processo que permitiu que cinco pessoas trabalhassem em paralelo sem atrasar nenhuma entrega.

**Lições aprendidas**

1. **Apontar horas desde o primeiro dia.** Sem apontamento, o custo realizado e o índice de desempenho de custo (CPI) só puderam ser registrados por premissa. Um registro simples, semanal, teria tornado o orçamento uma ferramenta de controle, e não só de planejamento.
2. **Datas fixas com escopo flexível funcionam, mas exigem começar cedo.** A regra de cortar escopo em vez de mover datas manteve todos os marcos. Ainda assim, duas opcionais só entraram em 24/11, depois do congelamento de 17/11: a folga das opcionais protege o prazo, mas não substitui começar as funcionalidades mais arriscadas primeiro.
3. **Validar no ambiente real antes do fechamento.** O APK do ambiente de homologação não alcançava os serviços, e isso só apareceu no fechamento do Período 2 (corrigido no mesmo dia, release `v0.2.1`). Várias validações em DES ficaram para o fim de cada período.
4. **Proteger a branch principal com verificações obrigatórias.** Depois do merge do Período 2, dois pipelines falharam na `main`; a correção levou 41 minutos, mas a proteção da branch não exigia o CI verde. Exigir o CI no merge evita o problema em vez de corrigi-lo.
5. **Um dono por funcionalidade, com um arquivo de estado, reduz a coordenação.** A divisão vertical (cada pessoa do banco ao app) e o arquivo de feature com status, decisões e pendências deixaram claro quem respondia por quê, e as mudanças em serviço de outro dono passaram a ser registradas no `AGENTS.md` daquele serviço.
6. **Assistentes de IA rendem quando o contexto está escrito.** Os agentes trabalharam melhor com as fontes de verdade explícitas (requisitos, arquitetura, `AGENTS.md` e arquivo da feature) e com revisão humana nos pontos de risco, como migrations de banco.
7. **Plano gratuito tem custo técnico.** O custo financeiro foi zero, mas os serviços hibernam: o primeiro acesso aos serviços Spring leva cerca de três minutos. A escolha de tecnologia precisa considerar o ambiente em que o sistema vai rodar.

## Controle de versões

Mudança começa neste `.md` e é repetida no `.docx` e no `.pdf` na mesma passada.

| Versão | Data | Autor | Notas da revisão |
| --- | --- | --- | --- |
| 1.0 | 28/11/2026 | Renato Douglas Nascimento Silva de Oliveira | Versão inicial no template da disciplina, com a release final `v0.4.0`. |
