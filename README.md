# Lê Ai

**Lê Ai** é um aplicativo social de leitura — no modelo Skoob/Letterboxd — cujo objetivo é **aumentar a adesão à leitura entre leitores brasileiros com 18 anos ou mais**. A tese de produto é que o hábito de leitura pode ser sustentado por três mecanismos: **registro** (ver o que já foi lido), **meta** (ter um alvo curto e alcançável) e **pertencimento** (ver amigos lendo). O aplicativo entrega os três.

O produto principal é um **app mobile nativo em Flutter**, acompanhado de uma **aplicação web em Vue + Tailwind** que cobre um subconjunto de funcionalidades (consulta, catálogo e conteúdo escrito). O backend segue arquitetura de **microsserviços** (Spring e NestJS) sobre **PostgreSQL no Neon**, com **RabbitMQ** para os fluxos assíncronos. O escopo completo, o modelo de domínio e as regras de negócio estão em [`docs/orquestador/REQUISITOS.md`](docs/orquestador/REQUISITOS.md) — a **fonte de verdade** do projeto —, e as decisões de arquitetura em [`docs/orquestador/documento-de-arquitetura.md`](docs/orquestador/documento-de-arquitetura.md).

## Integrantes

- Vicenzo Fonseca de Mello Souza
- Renato Douglas Nascimento Silva de Oliveira
- Henrique Moreira Gomes de Carvalho
- Kayke Emanoel de Souza Santos
- Ana Luiza de Freitas Rodrigues

## Orientadores

- Leonardo Vilela Cardoso
- Artur Martins Mol
- João Paulo Carneiro Aramuni

## Instruções de utilização

> **Versão final: [`v0.4.0`](https://github.com/ICEI-PUC-Minas-PMGES-TI/pmg-es-2026-2-ti5-6904100-le-ai/releases/tag/v0.4.0) (28/11/2026).** As 31 features de produto dos três períodos (10 prioritárias, 14 desejáveis e 7 opcionais) estão implementadas e na `main`, com os 130 requisitos funcionais. Releases anteriores: `v0.1.0` (Período 1), `v0.2.0` e `v0.2.1` (Período 2) e `v0.3.0` (Período 3).
>
> - **Web:** https://leai-web.onrender.com (ambiente DES/HML, que sobe no Render a partir da `main`). No plano gratuito, os serviços hibernam: a primeira chamada depois de um tempo parado pode levar até 3 minutos.
> - **App Android:** o APK `le-ai-v0.4.0-android.apk` está anexado à release `v0.4.0`.
> - **Documento da disciplina:** [`docs/README.md`](docs/README.md), com a arquitetura, a avaliação da arquitetura (ATAM) e o plano de testes.

Cada cliente e serviço traz no próprio `AGENTS.md` os pré-requisitos, as variáveis de ambiente (a partir do `.env.example` versionado) e os comandos para instalar, rodar e testar localmente:

- Serviços: [`identidade`](code/back/identidade/AGENTS.md), [`acervo`](code/back/acervo/AGENTS.md), [`leitura`](code/back/leitura/AGENTS.md) e [`social`](code/back/social/AGENTS.md)
- Clientes: [web](code/front/AGENTS.md) e [mobile](code/mobile/AGENTS.md)
- Carga do acervo: [`code/scripts/ingestao/`](code/scripts/ingestao/README.md)

Os contratos HTTP dos quatro serviços podem ser consultados num Swagger UI único com `docker compose -f docker-compose.docs.yml up` (em `localhost:8080`).

O código do projeto vive em [`code/`](code/):

- [`code/mobile/`](code/mobile) — app **Flutter** (produto principal)
- [`code/front/`](code/front) — SPA **web em Vue + Tailwind**
- [`code/back/`](code/back) — **microsserviços** de backend: `identidade`, `acervo`, `leitura` e `social`

A documentação vive em [`docs/`](docs/), com destaque para [`docs/orquestador/REQUISITOS.md`](docs/orquestador/REQUISITOS.md) (fonte de verdade do produto), [`docs/orquestador/plano-de-projeto.md`](docs/orquestador/plano-de-projeto.md) (processo de trabalho do grupo) e [`docs/orquestador/documento-de-arquitetura.md`](docs/orquestador/documento-de-arquitetura.md) (decisões de arquitetura). As convenções para desenvolvimento — inclusive para agentes de IA — estão em [`AGENTS.md`](AGENTS.md).
