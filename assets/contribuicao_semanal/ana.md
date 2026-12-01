# Sprint 3

### Semana 2 (09/09 - 15/09)

- 13/09: Scaffold do aplicativo mobile em Flutter
- 13/09: Design system do mobile com tokens e temas claro e escuro

# Sprint 4

### Semana 1 (16/09 - 22/09)

- 20/09: Atualização do DER para suportar mensageria com RabbitMQ
- 20/09: Configuração do RabbitMQ e da fila inicial de mensagens

### Semana 2 (23/09 - 29/09)

**Estante e ciclo de leitura (F-EST)**
- 26/09: Backend da estante e do ciclo de leitura no serviço `leitura`, com documentação de contrato e design
- 27/09: Última leitura, consulta do item da estante e revisão de 27/09 da F-EST
- 27/09: Estante e ações de leitura no front web e no mobile
- 29/09: Ações de estante na página do livro oficial (PR #44)

**Progresso de leitura (F-PRG)**
- 27/09: Backend para registrar, listar e excluir progresso, com tempo opcional e total de minutos, refletido na estante
- 27/09: Front web: serviço, regras e telas de registro e atualizações de progresso
- 29/09: Mobile: registro de progresso com fila offline
- 29/09: Remoção da edição de progresso no backend e no front web, com atualização do design

**Qualidade**
- 27/09: Refatorações de reuso (`erroDoCliente`, `dataLocal`, `PERCENTUAL_MAXIMO`)
- 29/09: Ajuste dos testes de notificações do mobile para usar progresso em memória

# Sprint 5

### Semana 2 (07/10 - 20/10)

**Favoritos, histórico e busca na estante (F-EST-2)**
- 16/10: Backend no serviço `leitura` para favoritos, histórico e busca na estante e nos favoritos
- 16/10: Front web: favoritos, busca na estante e histórico
- 17/10: Mobile: favoritos, busca na estante e histórico, com atualização de status, contrato e divergências da F-EST-2
- 18/10: Animação do coração ao favoritar

**Sessão de leitura cronometrada (F-SESSAO)**
- 17/10: Extração do envio de registro de progresso e implementação da sessão de leitura com modo de foco no mobile, com atualização da documentação de F-SESSAO

### Semana 3 (21/10 - 27/10)

**Sessão de leitura cronometrada (F-SESSAO)**
- 23/10: Correção no mobile para encerrar a sessão ao sair da conta, registro em documentação e merge do PR #56

# Sprint 6

### Semana 1 (04/11 - 10/11)

**Distribuição de notas nas estatísticas (F-STA-OPC)**
- 07/11: Contrato da distribuição de notas e implementação no backend (`leitura`), no front web e no mobile
- 07/11: Correções de rótulo acessível das notas no front web e no mobile e do parser da faixa no mobile
- 08/11: Leitura de baldes e notas no mesmo snapshot no `leitura`, inclusão de `distribuicaoNotas` nos testes e atualização de `qs` para corrigir audit
- 08/11: Melhorias no gráfico de distribuição de notas (balão medido e eixo adaptável no front web, correção do balão no teclado/mouse e do mock do admin, navegação por teclado no mobile, remoção da ajuda do card, atualização de divergências do protótipo e merge do PR #63)
