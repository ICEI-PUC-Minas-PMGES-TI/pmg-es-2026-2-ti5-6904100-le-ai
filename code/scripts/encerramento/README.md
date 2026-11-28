# Termo de encerramento — gerador do `.docx`

Preenche o template da disciplina (`template-encerramento.docx`, "Termo de Encerramento do Projeto", quatro seções) a partir de um `.md` canônico. Os dois termos do projeto saem daqui:

| Versão | Fonte (canônica) | Saída (derivada) |
|---|---|---|
| Gerência de Projetos | [`assets/gerencia/termo_de_encerramento_do_projeto.md`](../../../assets/gerencia/termo_de_encerramento_do_projeto.md) | `assets/gerencia/termo_de_encerramento_do_projeto.docx` e `.pdf` |
| Trabalho Interdisciplinar (oficial) | [`docs/10.encerramento.md`](../../../docs/10.encerramento.md) | `assets/encerramento/Termo_de_Encerramento_LeAi.docx` e `.pdf` |

Só a biblioteca padrão do Python. Na raiz do repositório:

```bash
python -I code/scripts/encerramento/gerar-termo-docx.py code/scripts/encerramento/template-encerramento.docx \
  assets/gerencia/termo_de_encerramento_do_projeto.md assets/gerencia/termo_de_encerramento_do_projeto.docx \
  "Gerência de Projetos de Software"

python -I code/scripts/encerramento/gerar-termo-docx.py code/scripts/encerramento/template-encerramento.docx \
  docs/10.encerramento.md assets/encerramento/Termo_de_Encerramento_LeAi.docx \
  "Trabalho Interdisciplinar — Engenharia de Software" --professores
```

O `.pdf` é exportado do `.docx` pelo Word (Salvar como PDF).

O que o gerador entende do `.md`: a linha `**Componentes da Equipe:**` (e `**Professores:**`, com `--professores`) vira o cabeçalho; cada `## ` vira uma seção numerada do template; `- ` vira marcador; `1. ` vira item numerado; `> ` vira citação; uma linha só em negrito vira subtítulo. Comentários HTML, âncoras, o título `# ` e linhas em itálico (`_..._`) ficam fora. A leitura para em `## Controle de versões`.

Mudou o `.md`, gere de novo o `.docx` e o `.pdf` na mesma passada.
