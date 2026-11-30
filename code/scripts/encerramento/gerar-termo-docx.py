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
    quebra = '<w:pageBreakBefore/>' if texto.startswith('Aprovação') else ''  # assinaturas numa página só
    return ('<w:p><w:pPr><w:pStyle w:val="ListParagraph"/><w:keepNext/>' + quebra +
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
tabela = []
LARGURA = 8504  # área útil do template: 11906 - 2 × 1701 (DXA)


def celula(texto, largura, cabecalho, direita):
    sombra = '<w:shd w:val="clear" w:color="auto" w:fill="D9D9D9"/>' if cabecalho else ''
    jc = 'right' if direita and not cabecalho else 'left'
    return (f'<w:tc><w:tcPr><w:tcW w:w="{largura}" w:type="dxa"/>{sombra}</w:tcPr>'
            f'<w:p><w:pPr><w:spacing w:before="20" w:after="20"/><w:jc w:val="{jc}"/>{rpr(cabecalho, size=18)}</w:pPr>'
            f'{runs(texto, bold=cabecalho, size=18)}</w:p></w:tc>')


def descarregar_tabela():
    if not tabela:
        return
    linhas_t = [[c.strip() for c in t.strip().strip('|').split('|')] for t in tabela]
    alinhamento = linhas_t[1] if len(linhas_t) > 1 and set(''.join(linhas_t[1])) <= set('-: ') else None
    dados = [linhas_t[0]] + (linhas_t[2:] if alinhamento else linhas_t[1:])
    direita = [a.strip().endswith(':') for a in alinhamento] if alinhamento else [False] * len(dados[0])
    n = len(dados[0])
    def limpo(t):
        return re.sub(r'[*`]', '', t)
    # peso pelo texto mais longo da coluna, mas nunca menor que a maior palavra (evita quebrar datas)
    pesos = [max(12, max(len(w) for r in dados for w in limpo(r[i] if i < len(r) else '').split() or ['']) * 7 // 5 + 6,
                 min(60, max(len(limpo(r[i] if i < len(r) else '')) for r in dados))) for i in range(n)]
    assinatura = [limpo(c).strip() == 'Assinatura' for c in dados[0]]
    if any(assinatura):  # espaço para assinar e para a data por extenso (dd/mm/aaaa)
        pesos = [max(p, 40) if a else max(p, 18) if limpo(c).strip() == 'Data' else p
                 for p, a, c in zip(pesos, assinatura, dados[0])]
    larguras = [int(LARGURA * p / sum(pesos)) for p in pesos]
    larguras[-1] += LARGURA - sum(larguras)
    bordas = ''.join(f'<w:{b} w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
                     for b in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
    xml = (f'<w:tbl><w:tblPr><w:tblW w:w="{LARGURA}" w:type="dxa"/><w:tblBorders>{bordas}</w:tblBorders>'
           '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="80" w:type="dxa"/>'
           '<w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>'
           + ''.join(f'<w:gridCol w:w="{w}"/>' for w in larguras) + '</w:tblGrid>')
    for i, r in enumerate(dados):
        cab = i == 0
        altura = '<w:trHeight w:val="850"/>' if any(assinatura) and not cab else ''
        xml += ('<w:tr>' + ('<w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>' if cab else f'<w:trPr><w:cantSplit/>{altura}</w:trPr>')
                + ''.join(celula(r[j] if j < len(r) else '', larguras[j], cab, direita[j]) for j in range(n)) + '</w:tr>')
    corpo.append(xml + '</w:tbl>')
    corpo.append(par('', after=60))
    tabela.clear()


def descarregar():
    if bloco:
        corpo.append(par(runs(' '.join(bloco))))
        bloco.clear()


for l in linhas:
    s = l.strip()
    if s.startswith('## Controle'):
        break
    if s.startswith('|'):
        descarregar()
        tabela.append(s)
        continue
    descarregar_tabela()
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
descarregar_tabela()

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
