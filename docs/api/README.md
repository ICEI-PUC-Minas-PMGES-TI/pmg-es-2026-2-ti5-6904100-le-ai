# Contratos HTTP

Um contrato OpenAPI 3.0.3 por serviço:

- [`identidade.yaml`](identidade.yaml): autenticação, conta, exclusão de conta, perfil, privacidade e seguidores.
- [`acervo.yaml`](acervo.yaml): busca com filtros, página do livro com nota geral e nota dos leitores, sinopse, cadastro oficial/pessoal e páginas de autor, editora e série.
- [`leitura.yaml`](leitura.yaml): estante, favoritos, histórico, ciclo de leitura, progresso, nota, resenha, reações, frases, desafios, sequência, estatísticas e a remoção interna pela moderação.
- [`social.yaml`](social.yaml): feed, interações, comentários, listas, recomendações, notificações (com o canal em tempo real) e moderação.

## Estado do contrato

Na versão final (`v0.4.0`, 28/11/2026), com os Períodos 1 a 3 implementados, os quatro contratos somam 135 operações, todas implementadas: 28 em `identidade`, 15 em `acervo`, 48 em `leitura` e 44 em `social`. Nenhuma operação está como planejada. Ao fim do Período 2 (25/10/2026) eram 117; o Período 3 acrescentou 18: o calendário da sequência e o job do lembrete (F-GAM-OPC), o histórico de janelas de desafio (F-DSF-OPC), as preferências e os dispositivos de push (F-NOT-OPC), a suspensão e a reativação de conta, no `social` e nas rotas internas do `identidade` (F-MOD-OPC), e as sugestões, o descarte em lote e o `PATCH /me/perfil` do opt-out (F-REC-ALG). A seção 8.10 da avaliação da arquitetura conferiu as 135 no runtime de DES. `x-implementation-status` ou `x-contract-status` diferencia esses estados; a presença de uma rota no spec não declara que o código existe.

Na implementação, o spec exposto em runtime (`/v3/api-docs` no Spring ou `@nestjs/swagger` no NestJS) deve permanecer equivalente ao arquivo commitado. A feature só troca o estado de `planned` após implementar e testar a operação.

## HTML estático

Os quatro contratos também estão em HTML, um arquivo por serviço, que abre com duplo clique, sem servidor e sem internet: **[`html/index.html`](html/index.html)**, com [`identidade`](html/identidade.html), [`acervo`](html/acervo.html), [`leitura`](html/leitura.html) e [`social`](html/social.html). O estado de cada operação (`implementation-status` ou `contract-status`) aparece logo abaixo do título dela. É o anexo dos contratos do Documento de Arquitetura.

Os arquivos são gerados com Redoc (`@redocly/cli` **2.75.0**, versão fixa no `package.json` e no `package-lock.json` do gerador) e não são editados à mão. Depois de mudar um YAML, gere de novo e commite o YAML e o HTML juntos:

```sh
node code/scripts/openapi-html/gerar.mjs
```

Precisa só do Node 20.19+ ou 22.12+; na primeira vez, o gerador instala a ferramenta com `npm ci` na pasta dele. Detalhes em [`code/scripts/openapi-html/README.md`](../../code/scripts/openapi-html/README.md). Para navegar e testar as rotas com o Swagger UI, use o `docker-compose.docs.yml` da raiz.

Os contratos assíncronos ficam separados em [`../mensageria/`](../mensageria/README.md). As VIEWs listadas em `x-database-contracts` são contratos de leitura entre schemas, não endpoints e não substituem autorização no servidor.
