<!-- Artefato de Gerência de Projetos. Template da disciplina: "Template encerramento projeto.docx"
     (quatro seções). Os números vêm do repositório em 28/11/2026: TAP nº 01, Declaração de Escopo,
     Lista de Riscos, Orçamento, plano de desenvolvimento, plano de testes (docs/9), ATAM (docs/8),
     releases e PRs do GitHub. O .docx e o .pdf são DERIVADOS deste arquivo
     (code/scripts/encerramento/). -->

# Gerência de Projetos de Software

## Termo de Encerramento do Projeto: Lê Ai

**Componentes da Equipe:** Vicenzo Fonseca de Mello Souza (gerente do projeto), Renato Douglas Nascimento Silva de Oliveira, Henrique Moreira Gomes de Carvalho, Kayke Emanoel de Souza Santos e Ana Luiza de Freitas Rodrigues

**Professores:** Leonardo Vilela Cardoso, Artur Martins Mol e João Paulo Carneiro Aramuni

## 1. Objetivo do projeto

O Termo de Abertura do Projeto (TAP nº 01), aprovado na reunião de abertura de 23/08/2026 e assinado pelos cinco integrantes (a última assinatura em 12/09/2026), definiu como objetivo:

> "Desenvolver e colocar em produção, até 15/12/2026, um aplicativo social de leitura, mobile em Flutter, web em Vue e backend em microsserviços, com o propósito de aumentar a adesão e a constância de leitura entre jovens brasileiros."

O produto se apoia em três mecanismos que sustentam o hábito de leitura: **registro** (o leitor enxerga o que já leu), **meta** (um alvo curto e alcançável) e **pertencimento** (o leitor vê o que os amigos estão lendo). Funcionalidade que não servisse a nenhum deles era candidata natural a corte. A linha de base aprovada no TAP foi:

| Item | Linha de base (TAP nº 01) |
| --- | --- |
| Gerente do projeto | Vicenzo Fonseca de Mello Souza |
| Patrocinadores | Prof. Leonardo Vilela Cardoso, Prof. Artur Martins Mol e Prof. João Paulo Carneiro Aramuni |
| Prazo | de 04/08/2026 a 15/12/2026 |
| Esforço | 720 h da equipe (5 integrantes × 8 h por semana × 18 semanas) |
| Custo | R$ 46.420,88 de custo econômico de referência, com desembolso de R$ 0,00 (planos gratuitos) |
| Escopo | app Flutter com o escopo completo, web Vue com um subconjunto, quatro microsserviços com mensageria e PostgreSQL, documentação de engenharia e artefatos de processo |

Em 29/09/2026, por controle de mudança, o público-alvo passou de 18 a 30 anos para leitores brasileiros com 18 anos ou mais.

## 2. Resumo do projeto

**A solução.** O **Lê Ai** é um aplicativo social de leitura, no modelo Skoob/Letterboxd. O produto principal é um app Android em **Flutter**, com o escopo completo; uma aplicação web em **Vue + Tailwind** cobre um subconjunto (catálogo, estante, resenhas, listas, perfil e feed). Não há paridade entre web e app, por decisão de escopo. O backend tem quatro microsserviços: `identidade` (conta, perfil, privacidade e seguidores) e `social` (feed, comentários, listas, recomendações, notificações e moderação) em Spring Boot com Java 21, e `acervo` (livros, busca, ingestão e capas) e `leitura` (estante, progresso, notas, resenhas, desafios, sequência e estatísticas) em NestJS com TypeScript.

Os serviços compartilham um PostgreSQL no Neon, com um schema por serviço; nenhum serviço lê a tabela de outro, só VIEWs que o dono expõe como contrato. Os fluxos assíncronos (feed, notificações, cache de capas, sinopse, métricas) passam pelo RabbitMQ, com outbox transacional, consumidores idempotentes e fila de mensagens mortas. A infraestrutura roda em planos gratuitos: Render, Neon, CloudAMQP, Cloudinary para capas, Brevo para e-mail, Firebase Cloud Messaging para push no Android e GitHub Actions para CI e jobs agendados.

**Como o trabalho foi organizado.** O ciclo de vida seguiu as nove etapas da Declaração de Escopo, da gerência ao encerramento. O desenvolvimento foi dividido em quatro períodos: a fundação (Período 0) e três períodos de funcionalidades, por prioridade, cada um fechado com uma release no GitHub. Cada integrante foi dono de funcionalidades de ponta a ponta (banco, serviço, web e app), com um arquivo por funcionalidade registrando status, decisões e pendências. O acompanhamento usou um quadro Kanban no GitHub, reuniões semanais com ata e relatórios individuais de contribuição. Foram 31 pull requests integrados e cerca de 850 commits na `main`.

**Escopo: planejado × entregue.** Os 130 requisitos funcionais foram distribuídos em 31 funcionalidades de produto, mais as 6 frentes de fundação (37 no total):

| Período | Planejado | Entregue |
| --- | --- | --- |
| 0. Fundação | 6 frentes: infraestrutura, CI, deploy, mensageria, design system e navegação | as 6, validadas no ambiente de homologação (DES) em 22/09/2026, com resíduos registrados que não bloquearam nenhuma funcionalidade (entre eles o build iOS) |
| 1. Prioritárias | 10 funcionalidades (54 requisitos essenciais) | as 10, na `main` em 29/09/2026; tag e release `v0.1.0` na virada para 30/09 |
| 2. Desejáveis | 14 funcionalidades (61 requisitos) | as 14, na `main` em 03/11/2026, releases `v0.2.0` e `v0.2.1` |
| 3. Opcionais | 7 funcionalidades (15 requisitos) | as 7, na `main` em 24/11/2026, release `v0.3.0`; duas delas integradas em 24/11, depois do congelamento de 17/11 |
| Refinamento | não planejado | a capa e o título do card da estante passaram a abrir a página do livro (27/11/2026) |

Nenhum requisito foi cortado. A **release final `v0.4.0`**, de 28/11/2026, reúne os quatro períodos e o refinamento, com o APK Android. Ficaram fora do entregue o registro de partes interessadas (TAP 2.3, item 5), que não foi elaborado, e o build iOS. As mudanças depois da baseline passaram pelo controle de mudança: nos requisitos, as decisões do grupo de 15/09/2026, as alterações de 29/09/2026 (entre elas o público-alvo) e a de 22/10/2026; no processo, um banco e um broker por ambiente em 25/09/2026 e a conta do Firebase, que passou da fundação para a funcionalidade de push em 06/10/2026.

**Cronograma: marcos planejados × realizados.** A regra do projeto foi não mover datas: o que não coubesse seria cortado, começando pelas opcionais.

| Marco | Data | Realizado |
| --- | --- | --- |
| M1 Lean Inception (Entrega 1) | 11/08/2026 | anterior ao repositório, sem registro de data |
| M2 Baseline dos requisitos | 25/08/2026 | requisitos em baseline em 25/08; as 37 funcionalidades já distribuídas por período em 23/08 |
| M3 TAP e kickoff (Entrega 2) | 01/09/2026 | TAP aprovado em 23/08, assinaturas completas em 12/09; Período 0 validado em DES em 22/09 |
| M4 Protótipos e avaliação heurística (Entrega 3) | 08/09/2026 | entregues, conforme a ata de 11/09 |
| M5 Fechamento do Período 1 (Entrega 4) | 29/09/2026 | no prazo: merge na `main` em 29/09; tag e release `v0.1.0` na virada para 30/09 |
| M6 Fechamento do Período 2 (Entrega 5) | 03/11/2026 | no prazo: `v0.2.0` e `v0.2.1` em 03/11 |
| M7 Congelamento de funcionalidades | 17/11/2026 | 5 das 7 opcionais integradas até 16/11; as outras 2 em 24/11. Plano de testes final em 16/11 e ATAM em 19 e 20/11 |
| M8 Congelamento de código e produção | 24/11/2026 | em parte: Período 3 na `main`, release `v0.3.0` e deploy no Render em 24/11; não houve ambiente de produção separado do de homologação, e o pitch ficou para a Entrega 6 |
| M9 Entrega final (Entrega 6) | 01/12/2026 | release final `v0.4.0`, Documento de Arquitetura final e este termo prontos em 28/11 |
| M10 Apresentação | 15/12/2026 | prevista |

**Custos: previsto × realizado.**

| Item de custo (TAP 4) | Previsto (R$) | Realizado |
| --- | ---: | --- |
| 4.1 Recursos humanos (720 h × R$ 45,00) | 32.400,00 | não medido: a equipe não apontou horas |
| 4.2 Hardware (depreciação de 5 notebooks próprios) | 2.109,38 | custo econômico, sem desembolso |
| 4.3 Rede e hospedagem (equivalente pago de Render e Neon) | 1.336,50 | R$ 0,00: planos gratuitos |
| 4.4 Software de terceiros (assistentes de IA) | 2.475,00 | custo econômico, sem desembolso pelo projeto |
| 4.5 Orientação docente (54 h × R$ 150,00) | 8.100,00 | custo econômico, sem desembolso |
| **Total** | **46.420,88** | **desembolso de R$ 0,00** |

O desembolso foi de **R$ 0,00**: Render, Neon, CloudAMQP, Cloudinary, Brevo, Firebase e GitHub Actions foram usados nos planos gratuitos, sem estouro de limite registrado. No último status do orçamento (26/10/2026), o custo econômico realizado era de R$ 30.947,25 (66,7% da linha de base), com CPI de 1,00. Esse índice é premissa, e não medição: sem apontamento de horas, o realizado repete o orçado. Pela mesma premissa, o acumulado chega a R$ 41.263,00 no fim de novembro (88,9%).

**Riscos: previstos × ocorridos.** Os dez riscos da Lista de Riscos:

| Risco | Ocorreu? | O que aconteceu |
| --- | --- | --- |
| R1 Escopo não caber até o congelamento | em parte | todo o escopo entrou, mas duas opcionais só foram integradas em 24/11, depois do congelamento de 17/11 |
| R2 Requisitos mudarem demais | em parte | mudanças pontuais, todas pelo controle de mudança (15/09, 29/09 e 22/10) |
| R3 Duas funcionalidades quebrarem a integração | não | os contratos (OpenAPI, eventos e VIEWs) seguraram; o ATAM não achou nenhum acoplamento entre serviços |
| R4 `desenvolvimento` ou `main` quebrada | sim, uma vez | depois do merge do Período 2, dois pipelines falharam na `main`; corrigido em 41 minutos |
| R5 Falha de deploy descoberta tarde | sim, uma vez | o APK de homologação não alcançava os serviços; descoberto no fechamento do Período 2 e corrigido no mesmo dia (`v0.2.1`) |
| R6 Estouro de plano gratuito | não | o acervo ocupa cerca de 2% do limite do Neon (medição de 24/09) |
| R7 Conta ou credencial externa indisponível | sim | a conta do Firebase ficou pendente de 22/09 a 20/11; a senha do administrador de DES não estava disponível para testar a suspensão de conta |
| R8 Indisponibilidade de um integrante | sem registro | nenhuma ocorrência registrada em ata |
| R9 Vulnerabilidade em dependências | sim | 44 alertas na `main` em 30/10, corrigidos no merge do Período 2; restam 5 alertas moderados no fechamento |
| R10 Agentes de IA fora do requisito | mitigado | `AGENTS.md` em cada subprojeto, arquivo da funcionalidade como estado e revisão humana das migrations |

## 3. Artefatos entregues

**Produto (release final `v0.4.0`)**

- **App Android (Flutter):** cadastro e login, perfil e privacidade, busca e catálogo com cerca de 11 mil livros carregados da Open Library, livro pessoal, estante e ciclo de leitura, progresso com fila offline, sessão cronometrada, notas, resenhas e frases, desafios, sequência diária com calendário e lembrete, estatísticas, feed social, listas, recomendações entre leitores e por algoritmo, notificações in-app e push, e exclusão de conta. As telas reais estão na seção 7 do documento da disciplina (`docs/7.solucao.md`).
- **Aplicação web (Vue):** o subconjunto previsto no TAP, mais o painel de moderação do administrador, publicada em `leai-web.onrender.com`.
- **Backend:** quatro microsserviços com 135 operações HTTP documentadas em OpenAPI (`docs/api/`, também em HTML), 27 JSON Schemas de mensageria, com 25 tipos de evento, o envelope e os tipos comuns (`docs/mensageria/`) e 65 tabelas e 12 VIEWs de contrato no banco (`docs/diagramas/DER.md`).
- **Cobertura do escopo:** os 130 requisitos funcionais (54 essenciais, 61 desejáveis e 15 opcionais), em 31 funcionalidades de produto.

**Engenharia e qualidade**

- **Documentação:** documento de requisitos, Documento de Arquitetura de Software (versão final v1.12, com as decisões de stack, dados, mensageria e infraestrutura), Documento de Design e o documento da disciplina (`docs/`), com modelagem, protótipos de 79 telas em HTML, avaliação heurística dos protótipos, telas reais da solução e avaliação da arquitetura.
- **Plano de testes:** 887 casos de teste, cada um ligado a um teste automatizado. Na última execução do CI, passaram os 4.489 testes dos sete projetos (quatro serviços, web, app e script de ingestão), sem falha e sem teste pulado. Das 48 lacunas levantadas, 11 foram fechadas, 9 em parte e 28 seguem abertas, cada uma com dono.
- **Avaliação da arquitetura (ATAM):** seis cenários avaliados; cinco medidos em DES (19 e 20/11/2026) e repetidos na versão final (28/11/2026), e o de mensageria com falhas forçadas medido no ambiente local. Segurança atende (26 de 26 acessos não autorizados negados), a busca responde com p95 de 287,5 ms sob carga leve, o isolamento entre serviços se manteve (nenhuma referência a tabela de outro schema) e o risco principal é o tempo de inicialização dos serviços Spring no plano gratuito, de cerca de três minutos.

**Gerência e processo** (`assets/gerencia/`, `assets/atas/` e `docs/orquestador/`)

- Termo de Abertura do Projeto nº 01, assinado pelos cinco integrantes.
- Declaração de Escopo, com os dez marcos e o bloco de aprovação.
- Estrutura Analítica do Projeto (EAP), com 71 pacotes de trabalho e dicionário.
- Matriz de Responsabilidades (RACI), com 44 linhas de atividade.
- Orçamento do Projeto e planilha de previsões do orçamento.
- Previsões do Cronograma.
- Lista de Riscos, com dez riscos.
- Plano de Comunicação e Plano de Qualidade.
- Plano de projeto, com o processo de trabalho e o Definition of Done, e o plano de desenvolvimento por período.
- Atas das reuniões semanais e relatórios individuais de contribuição.

## 4. Conclusões

**Objetivo × resultado.** O objetivo do TAP foi atingido. O aplicativo social de leitura existe nas três camadas pedidas, entrega os três mecanismos (registro, meta e pertencimento) e está no ar no Render, com a release final publicada e o APK disponível. Todo o escopo funcional entrou, sem corte, dentro das datas e sem desembolso. Os requisitos de qualidade do TAP ficaram assim:

| Requisito de qualidade (TAP 1.7) | Resultado |
| --- | --- |
| Usabilidade: protótipos avaliados antes do desenvolvimento | atendido: avaliação heurística dos protótipos do caminho crítico (Entrega 3) |
| Desempenho: telas principais em até 2 s | atendido: busca com p95 de 287,5 ms e feed com p95 de 992,5 ms, medidos do Brasil contra os servidores em Oregon |
| Disponibilidade, admitida a latência inicial do plano gratuito | atendido em parte: os serviços ficam no ar, mas o primeiro acesso aos serviços Spring leva cerca de três minutos, acima do tempo de espera dos clientes |
| Segurança: hash de senha, token, recuperação de uso único e LGPD | atendido: 26 de 26 tentativas de acesso não autorizado negadas no ATAM; exclusão de conta conforme a LGPD |
| Manutenibilidade: testes junto com a funcionalidade e CI verde | atendido em parte: 4.489 testes no CI, sem falha, mas o CI verde não era obrigatório para o merge na `main` |
| Portabilidade: Android e iOS; web nos navegadores atuais | atendido em parte: Android e web; o build iOS não foi feito |
| Custo operacional: tudo dentro de planos gratuitos | atendido: desembolso de R$ 0,00 |

Ficaram ainda estas pendências registradas: a suspensão de conta não foi exercitada no ambiente de homologação, por falta da senha de administrador; o lembrete de sequência ainda não foi visto chegar nesse ambiente; o registro de partes interessadas não foi elaborado; e as horas da equipe não foram medidas. O vídeo de apresentação e o pitch seguem em produção para a Entrega 6 e a apresentação de 15/12.

**Principais contribuições.** Um produto completo e testado, com arquitetura de microsserviços com isolamento real de dados (schema por serviço e acesso só por VIEW de contrato), duas stacks convivendo pelos mesmos contratos HTTP e de eventos, mensageria confiável com outbox e idempotência, integração contínua em sete projetos, documentação rastreável do requisito ao caso de teste e ao teste automatizado, e um processo que permitiu que cinco pessoas trabalhassem em paralelo sem atrasar nenhuma entrega.

**Lições aprendidas**

1. **Apontar horas desde o primeiro dia.** Sem apontamento, o custo realizado e o CPI só puderam ser registrados por premissa. Um registro simples, semanal, teria tornado o orçamento uma ferramenta de controle, e não só de planejamento.
2. **Datas fixas com escopo flexível funcionam, mas exigem começar cedo.** A regra de cortar escopo em vez de mover datas manteve os marcos. Ainda assim, duas opcionais só entraram em 24/11, depois do congelamento de 17/11: a folga das opcionais protege o prazo, mas não substitui começar primeiro pelo que é mais arriscado.
3. **Validar no ambiente real antes do fechamento.** O APK do ambiente de homologação não alcançava os serviços, e isso só apareceu no fechamento do Período 2. Várias validações em DES ficaram para o fim de cada período.
4. **Proteger a branch principal com verificações obrigatórias.** Depois do merge do Período 2, dois pipelines falharam na `main`, porque a proteção da branch não exigia o CI verde. A correção levou 41 minutos, mas exigir o CI no merge teria evitado a quebra.
5. **Um dono por funcionalidade, com um arquivo de estado, reduz a coordenação.** A divisão vertical e o arquivo de cada funcionalidade deixaram claro quem respondia por quê, e as mudanças em serviço de outro dono passaram a ser registradas no `AGENTS.md` daquele serviço.
6. **Credenciais e contas externas são parte do cronograma.** A conta do Firebase ficou pendente por dois meses, e a falta da senha de administrador impediu um teste em DES. Contas, senhas e credenciais precisam de dono e prazo, como qualquer tarefa.
7. **Assistentes de IA rendem quando o contexto está escrito.** Os agentes trabalharam melhor com as fontes de verdade explícitas (requisitos, arquitetura, `AGENTS.md` e arquivo da funcionalidade) e com revisão humana nos pontos de risco, como migrations de banco.
8. **Contratos explícitos permitem trabalho paralelo.** Specs OpenAPI por serviço, JSON Schemas de eventos e VIEWs de contrato deixaram cinco pessoas trabalharem em quatro serviços ao mesmo tempo, e o ATAM confirmou que nenhum serviço ficou acoplado ao banco de outro.
9. **Testes junto com a funcionalidade.** Exigir testes no Definition of Done de cada funcionalidade fez a suíte crescer com o produto, até os 4.489 testes da versão final, e deu segurança para integrar o trabalho de cinco pessoas.
10. **Plano gratuito tem custo técnico.** O custo financeiro foi zero, mas os serviços hibernam, e os serviços Spring levam cerca de três minutos para acordar, acima do tempo de espera dos clientes. A escolha da stack precisa considerar onde o sistema vai rodar.

## 5. Aprovação

> Bloco de aprovação acrescentado ao template da disciplina, no mesmo formato do item 5 do TAP nº 01, assinado pelos cinco integrantes.

Os integrantes abaixo declaram encerrado o projeto Lê Ai, com as entregas, os resultados e as pendências registrados neste termo.

| Nome | Papel no projeto | Data | Assinatura |
| --- | --- | --- | --- |
| Vicenzo Fonseca de Mello Souza | Gerente do projeto | | |
| Renato Douglas Nascimento Silva de Oliveira | Desenvolvedor full-stack | | |
| Henrique Moreira Gomes de Carvalho | Desenvolvedor full-stack | | |
| Kayke Emanoel de Souza Santos | Desenvolvedor full-stack | | |
| Ana Luiza de Freitas Rodrigues | Desenvolvedora full-stack | | |

## Controle de versões

Mudança começa neste `.md` e é repetida no `.docx` e no `.pdf` na mesma passada.

| Versão | Data | Autor | Notas da revisão |
| --- | --- | --- | --- |
| 1.0 | 28/11/2026 | Renato Douglas Nascimento Silva de Oliveira | Versão inicial no template da disciplina, com a release final `v0.4.0`. |
| 1.1 | 28/11/2026 | Renato Douglas Nascimento Silva de Oliveira | Versão completa: linha de base do TAP, escopo, marcos, custos, riscos e requisitos de qualidade em tabelas. Incorpora o conteúdo da versão do Trabalho Interdisciplinar (solução técnica, ATAM, contribuições e lições) e passa a ser o único termo de encerramento do projeto. |
| 1.2 | 30/11/2026 | Renato Douglas Nascimento Silva de Oliveira | Bloco de aprovação (seção 5) com o nome, o papel, a data e a assinatura dos cinco integrantes. |
