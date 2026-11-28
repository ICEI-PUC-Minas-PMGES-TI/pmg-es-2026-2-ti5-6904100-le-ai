"""Preenche o template "Termo de Encerramento do Projeto" a partir de um .md canônico.

Uso: python -I gerar_encerramento.py <template.docx> <entrada.md> <saida.docx> <cabecalho> [--professores]
"""
import re
import sys
import zipfile
from xml.sax.saxutils import escape

tpl, md_path, out, cabecalho = sys.argv[1:5]
com_professores = '--professores' in sys.argv

ARIAL = '<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>'


def rpr(bold=False, italic=False, size=24):
    return ('<w:rPr>' + ARIAL + ('<w:b/>' if bold else '') + ('<w:i/>' if italic else '')
            + f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/></w:rPr>')


def runs(texto, bold=False, italic=False, size=24):
    texto = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', texto)  # links: só o texto
    texto = texto.replace('`', '')
    partes = re.split(r'(\*\*[^*]+\*\*)', texto)
    xml = ''
    for p in partes:
        if not p:
            continue
        b = bold
        if p.startswith('**') and p.endswith('**'):
            p, b = p[2:-2], True
        xml += f'<w:r>{rpr(b, italic, size)}<w:t xml:space="preserve">{escape(p)}</w:t></w:r>'
    return xml


def par(conteudo, ppr_extra='', jc='both', ind='<w:ind w:left="360"/>', after=120):
    return (f'<w:p><w:pPr>{ppr_extra}<w:spacing w:after="{after}"/>{ind}<w:jc w:val="{jc}"/>'
            f'{rpr()}</w:pPr>{conteudo}</w:p>')


def titulo_centro(texto, size=28):
    return (f'<w:p><w:pPr><w:spacing w:after="120"/><w:jc w:val="center"/>{rpr(True, size=size)}</w:pPr>'
            f'{runs(texto, bold=True, size=size)}</w:p>')


def secao(texto):
    return ('<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:keepNext/>'
            '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>'
            f'<w:spacing w:before="240" w:after="120"/><w:contextualSpacing w:val="0"/>{rpr(True)}</w:pPr>{runs(texto, bold=True)}</w:p>')


def marcador(texto):
    return ('<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:numPr><w:ilvl w:val="0"/>'
            f'<w:numId w:val="2"/></w:numPr><w:spacing w:after="80"/><w:jc w:val="both"/>{rpr()}</w:pPr>'
            f'{runs(texto)}</w:p>')


md = open(md_path, encoding='utf-8').read()
md = re.sub(r'<!--.*?-->', '', md, flags=re.S)
linhas = md.splitlines()

corpo = [titulo_centro(cabecalho), titulo_centro('Termo de Encerramento do Projeto: Lê Ai')]
equipe = next(l for l in linhas if l.startswith('**Componentes da Equipe:**'))
corpo.append(titulo_centro(equipe.replace('**', ''), size=24))
if com_professores:
    prof = next(l for l in linhas if l.startswith('**Professores:**'))
    corpo.append(titulo_centro(prof.replace('**', ''), size=24))
corpo.append(par('', after=0))

bloco = []


def descarregar():
    if bloco:
        corpo.append(par(runs(' '.join(bloco))))
        bloco.clear()


for l in linhas:
    s = l.strip()
    if s.startswith('## Controle'):
        break
    if (not s or s.startswith('<a name') or s.startswith('# ') or s.startswith('_')
            or s.startswith('**Componentes') or s.startswith('**Professores')):
        descarregar()
        continue
    m = re.match(r'^##\s+(?:[\d.]+\s+)?(.*)$', s)
    if m:
        descarregar()
        if 'Termo de Encerramento' in s:
            continue
        corpo.append(secao(m.group(1)))
    elif s.startswith('- '):
        descarregar()
        corpo.append(marcador(s[2:]))
    elif re.match(r'^\d+\.\s', s):
        descarregar()
        corpo.append(par(runs(s), ind='<w:ind w:left="720" w:hanging="360"/>', after=100))
    elif s.startswith('> '):
        descarregar()
        corpo.append(par(runs(s[2:], italic=True), ind='<w:ind w:left="720" w:right="360"/>'))
    elif re.fullmatch(r'\*\*[^*]+\*\*', s):
        descarregar()
        corpo.append(par(runs(s), ppr_extra='<w:keepNext/>', jc='left', after=80))
    else:
        bloco.append(s)
descarregar()

with zipfile.ZipFile(tpl) as zin:
    doc = zin.read('word/document.xml').decode('utf-8')
    ini = doc.index('<w:body>') + len('<w:body>')
    fim = doc.index('<w:sectPr')
    doc = doc[:ini] + ''.join(corpo) + doc[fim:]
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename.endswith('/'):
                continue
            dados = doc.encode('utf-8') if item.filename == 'word/document.xml' else zin.read(item.filename)
            zout.writestr(item, dados)
print('ok', out, len(corpo), 'parágrafos')
