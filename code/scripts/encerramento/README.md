# Termo de encerramento — gerador do `.docx`

Preenche o template da disciplina (`template-encerramento.docx`, "Termo de Encerramento do Projeto", quatro seções) a partir do `.md` canônico, [`assets/gerencia/termo_de_encerramento_do_projeto.md`](../../../assets/gerencia/termo_de_encerramento_do_projeto.md). O termo é único no projeto e vale para Gerência de Projetos e para o Trabalho Interdisciplinar.

Só a biblioteca padrão do Python. Na raiz do repositório:

```bash
python -I code/scripts/encerramento/gerar-termo-docx.py code/scripts/encerramento/template-encerramento.docx \
  assets/gerencia/termo_de_encerramento_do_projeto.md assets/gerencia/termo_de_encerramento_do_projeto.docx \
  "Gerência de Projetos de Software" --professores
```

O `.pdf` é exportado do `.docx` pelo Word (Salvar como PDF).

O que o gerador entende do `.md`: a linha `**Componentes da Equipe:**` (e `**Professores:**`, com `--professores`) vira o cabeçalho; cada `## ` vira uma seção numerada do template; tabelas em Markdown viram tabelas com cabeçalho cinza (coluna com `---:` alinhada à direita); `- ` vira marcador; `1. ` vira item numerado; `> ` vira citação; uma linha só em negrito vira subtítulo. A seção `Aprovação` começa em página nova, e a tabela com coluna `Assinatura` ganha linhas altas e as colunas de data e de assinatura mais largas. Comentários HTML, âncoras, o título `# ` e linhas em itálico (`_..._`) ficam fora. A leitura para em `## Controle de versões`.

Mudou o `.md`, gere de novo o `.docx` e o `.pdf` na mesma passada.
