#!/usr/bin/env python3
"""Converte calibration/audit_report.html em um apêndice LaTeX ilustrado.

O relatório original e suas medições não são recalculados. As tabelas e os
painéis Plotly são capturados diretamente após renderização no Chromium.

Uso:
    python gerar_mb_pendice.py --source ~/Work/moeabench/calibration/audit_report.html

Dependências Python: beautifulsoup4, playwright, plotly, Pillow.
É necessário Chromium ou Google Chrome instalado. O Playwright pode usar a
instalação existente, sem playwright install chromium.
"""
from __future__ import annotations

import argparse
import html
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

try:
    from bs4 import BeautifulSoup
    from playwright.sync_api import sync_playwright, TimeoutError as BrowserTimeout
    from PIL import Image
except ImportError as err:
    raise SystemExit(
        'Dependência ausente: '+str(err)+'\n'
        'Instale no venv: python -m pip install beautifulsoup4 playwright plotly Pillow'
    ) from err


def default_source():
    candidates = [
        Path.cwd()/"calibration/audit_report.html",
        Path.cwd()/"audit_report.html",
        Path.home()/"Work/moeabench/calibration/audit_report.html",
    ]
    return next((p for p in candidates if p.is_file()), candidates[0])


def latex_escape(s: str) -> str:
    swaps = {'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$',
             '#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}',
             '^':r'\textasciicircum{}'}
    return ''.join(swaps.get(c,c) for c in s)


def offline_plotly(original: str) -> tuple[str, bool]:
    # A página inclui o script CDN repetidamente: embedar só um plotly.js antes
    # do primeiro gráfico evita dependência de rede e downloads repetidos.
    pattern = re.compile(r'<script\b[^>]*\bsrc=["\']https://cdn\.plot\.ly/[^>]*>\s*</script>', re.I)
    count = len(pattern.findall(original))
    if not count:
        return original, False
    try:
        from plotly.offline import get_plotlyjs
        js = get_plotlyjs()
    except ImportError:
        print('AVISO: Plotly Python não instalado: gráficos podem exigir acesso ao CDN.',file=sys.stderr)
        return original, False
    first=True
    def replace(_):
        nonlocal first
        if first:
            first=False
            return '<script>'+js+'</script>'
        return ''
    return pattern.sub(replace,original), True


def chrome_launch(playwright, browser_path: str | None):
    launch_args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-sandbox']
    if browser_path:
        return playwright.chromium.launch(executable_path=browser_path, headless=True, args=launch_args)
    for executable in ('chromium','chromium-browser','google-chrome','google-chrome-stable'):
        binary=shutil.which(executable)
        if binary:
            return playwright.chromium.launch(executable_path=binary,headless=True,args=launch_args)
    try:
        return playwright.chromium.launch(headless=True,args=launch_args)
    except Exception as e:
        raise RuntimeError('Não encontrei o Chromium/Chrome. Instale o navegador ou passe --chrome /caminho/do/binario.') from e


def ensure_screenshot(locator, target: Path, *, min_width=300):
    locator.scroll_into_view_if_needed(timeout=90000)
    bbox=locator.bounding_box(timeout=90000)
    if not bbox or bbox['width']<min_width or bbox['height']<16:
        return False
    locator.screenshot(path=str(target),animations='disabled',timeout=90000,scale='device')
    # Proteção contra captura de conteúdo vazio (JS não inicializado etc.)
    with Image.open(target) as im:
        if im.width < min_width:
            target.unlink(missing_ok=True)
            return False
    return True


def fig_macro(filename: str, caption: str, tag: str) -> str:
    return r'\MBPAfig{' + latex_escape(filename) + '}{' + latex_escape(caption) + '}{'+tag+'}\n'


def make_tex(items: list[dict], methodology: list[dict], headline: str, preface: str) -> str:
    out=[
        '% Gerado automaticamente a partir de calibration/audit_report.html.\n',
        '% Manter o relatório de origem como registro dos resultados.\n',
        r'\section{Procedimento de calibração e organização do relatório}'+'\n',
        'O relatório de auditoria clínica do MoeaBench, identificado na fonte como '
        +r'\emph{'+latex_escape(headline)+r'}, reúne indicadores de desempenho e'
        +' índices de qualidade para problemas DTLZ e DPF. A apresentação conserva'
        +' os valores, as cores e a estrutura das tabelas da versão examinada.\n\n',
    ]
    if preface:
        out.append('O documento de origem descreve o seguinte delineamento experimental: '
                   +latex_escape(preface[:700])+'.\n\n')
    for j,m in enumerate(methodology,1):
        out.append(fig_macro(m['file'],f'Quadro metodológico {j} do relatório de calibração.',f'metodo:{j}'))
    out.append('\n'+r'\section{Resultados de calibração por problema}'+'\n')
    for item in items:
        name=item['name']
        out.append('\n'+r'\subsection{'+latex_escape(name)+'}\n')
        if item.get('setup'):
            out.append(latex_escape(item['setup'])+'\n\n')
        for m in item['blocks']:
            out.append(fig_macro(m['file'],m['caption'],m['tag']))
    return ''.join(out)


def write_package(outdir:Path, items:list[dict],methods:list[dict],headline:str,preface:str):
    (outdir/'preambulo.tex').write_text(r'''% mb-pendice/preambulo.tex -- incluir antes de \begin{document}.
\usepackage{graphicx}
\usepackage{pdflscape}
\usepackage{float}
\newcommand{\MBPAfig}[3]{%
  \clearpage
  \begin{landscape}
  \begin{figure}[H]
    \centering
    \includegraphics[width=0.99\linewidth,height=0.79\textheight,keepaspectratio]{mb-pendice/figuras/#1}%
    \caption{#2}\label{fig:mbpendice:#3}
  \end{figure}
  \end{landscape}%
}
''',encoding='utf8')
    (outdir/'conteudo.tex').write_text('% Inserir no corpo da monografia, após iniciar o apêndice.\n\\input{mb-pendice/mb-apendice.tex}\n',encoding='utf8')
    (outdir/'mb-apendice.tex').write_text(make_tex(items,methods,headline,preface),encoding='utf8')
    nfig=len(methods)+sum(len(x['blocks']) for x in items)
    (outdir/'LEIA-ME.md').write_text(f'''# Apêndice de calibração clínica MoeaBench

O material foi gerado a partir de `calibration/audit_report.html` do repositório MoeaBench.
Relatório original: **{headline}**.
Problemas identificados: **{len(items)}**. Imagens capturadas: **{nfig}**.

## Instalação na monografia

Copie o diretório completo `mb-pendice/` ao lado de `main.tex`.
No preâmbulo, acrescente: `\\input{{mb-pendice/preambulo}}`.
No corpo, após o comando `\\appendix` ou dentro do ambiente de apêndices que sua classe define:

```latex
\\chapter{{Relatório de calibração clínica do MoeaBench}}
\\input{{mb-pendice/conteudo}}
```

O preâmbulo usa `pdflscape`, para permitir leitura das matrizes amplas em páginas A4 na horizontal.
As legendas identificam cada problema e tipo de informação; resultados não foram recalculados.
Os arquivos `figuras/*.png` são capturas do HTML renderizado, incluindo as cores e os gráficos Plotly.

Para reconstruir, execute o script `gerar_mb_pendice.py` a partir do HTML original.
''',encoding='utf8')


def compile_preview(outdir:Path):
    import subprocess
    tex = r'''\documentclass[a4paper,12pt]{report}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[brazil]{babel}
\usepackage{geometry}
\geometry{margin=2.6cm}
\input{mb-pendice/preambulo}
\begin{document}
\tableofcontents
\appendix
\chapter{Relatório de calibração clínica do MoeaBench}
\input{mb-pendice/conteudo}
\end{document}
'''
    parent=outdir.parent
    base=parent/'mb-pendice-previa'
    src=base.with_suffix('.tex')
    src.write_text(tex,encoding='utf8')
    for run in range(2):
        r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-output-directory',str(parent),src.name],cwd=parent,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=120)
        if r.returncode:
            print('Aviso: prévia LaTeX não pôde ser compilada.',file=sys.stderr)
            print(r.stdout[-2500:],file=sys.stderr)
            return None
    return base.with_suffix('.pdf')


def normalize_keep(keep):
    if not keep:
        return None
    vals=[]
    for item in keep:
        for tok in str(item).split(','):
            tok=tok.strip()
            if tok:
                vals.append(tok.upper())
    return vals or None


def selected_name(name:str, keep:list[str]|None)->bool:
    if keep is None:
        return True
    upper=name.upper()
    for token in keep:
        if token == 'DPF':
            if upper.startswith('DPF'):
                return True
        elif upper == token or upper.startswith(token+' '):
            return True
    return False


def build_package(src:Path, target:Path, *, chrome:str|None=None, plotly_timeout:int=8000, preview:bool=True, keep:list[str]|None=None) -> tuple[Path, Path|None]:
    source=src.expanduser().resolve()
    if not source.is_file():
        raise FileNotFoundError(f'Arquivo HTML não encontrado: {source}')
    data=source.read_text('utf-8')
    soup=BeautifulSoup(data,'html.parser')
    original_sections=soup.select('.mop-section')
    if not original_sections:
        raise ValueError('O HTML não contém os blocos .mop-section esperados no relatório MoeaBench.')
    target=target.expanduser().resolve()
    target.mkdir(parents=True,exist_ok=True)
    figdir=target/'figuras';figdir.mkdir(exist_ok=True)
    (target/'audit_report-origem.sha256').write_text(__import__('hashlib').sha256(source.read_bytes()).hexdigest()+'  calibration/audit_report.html\n')
    title=(soup.title.get_text(' ',strip=True) if soup.title else 'MoeaBench calibration')
    preface=''
    expl=soup.select_one('.didactic-box')
    if expl:
        para=expl.find('p')
        if para:preface=para.get_text(' ',strip=True)
    modified,js_offline=offline_plotly(data)
    print(f'Origem: {source} ({len(data):,} caracteres); problemas: {len(original_sections)}; Plotly offline: {js_offline}',flush=True)
    figures=[];methodology=[]
    with tempfile.TemporaryDirectory(prefix='mb-pendice-') as tmp, sync_playwright() as pw:
        temphtml=Path(tmp)/'relatorio-render.html';temphtml.write_text(modified,encoding='utf8')
        browser=chrome_launch(pw,chrome)
        context=browser.new_context(viewport={'width':1800,'height':1100},device_scale_factor=1.7,locale='en-US')
        page=context.new_page()
        page.set_content(modified,wait_until='load',timeout=120000)
        page.add_style_tag(content='''
          body {padding:24px!important;margin:0!important;}
          .mop-section {box-shadow:none!important;border:none!important;padding:12px!important;margin:0!important;}
          table {font-size:0.9rem!important;}
          .plotly-graph-div {width: 100%!important; min-width: 900px!important;}
        ''')
        n=page.locator('.mop-section').count()
        if n!=len(original_sections):
            print(f'AVISO: navegador identificou {n} problemas, fonte tem {len(original_sections)}',file=sys.stderr)
        for k in range(page.locator('.didactic-box table').count()):
            target_file=f'metodologia-{k+1:02d}.png'
            loc=page.locator('.didactic-box table').nth(k)
            if ensure_screenshot(loc,figdir/target_file,min_width=200):
                methodology.append({'file':target_file})
        problems=[]
        keep = normalize_keep(keep)
        for i in range(n):
            sec=page.locator('.mop-section').nth(i)
            name=sec.locator('h2').first.inner_text(timeout=120000).split(' Benchmark')[0].strip()
            slug=re.sub(r'[^A-Za-z0-9_-]+','-',name).lower()
            sel=original_sections[i]
            setup_div=sel.select_one('h2 + div')
            if setup_div:
                rawtxt=setup_div.get_text(' ',strip=True)
                setup=re.sub(r'\s+',' ',rawtxt)
                # Text is metadata in the appendix. Do not reproduce lengthy tuning prose.
                setup=setup.split('Algorithm Setup:')[0].replace('Problem Setup:','Configuração do problema:').strip()
            else:setup=''
            if not selected_name(name, keep):
                print(f'  {name}: ignorado pela seleção.', flush=True)
                continue
            item={'name':name,'setup':setup,'blocks':[]}
            # Technical performance table, clinical Q matrix, and further tables.
            tables=sec.locator('table')
            for j in range(tables.count()):
                filename=f'{slug}-tabela-{j+1:02d}.png'
                if not ensure_screenshot(tables.nth(j),figdir/filename):continue
                kind='indicadores de desempenho' if j==0 else 'matriz de qualidade clínica' if j==1 else f'quadro complementar {j-1}'
                item['blocks'].append({'file':filename,'tag':f'{slug}:tab:{j+1}',
                                       'caption':f'{name}: {kind}, conforme o relatório de calibração.'})
            plots=sec.locator('.plotly-graph-div')
            for j in range(plots.count()):
                plot=plots.nth(j)
                try:
                    plot.wait_for(state='visible',timeout=30000)
                    plot.evaluate('el => { if (el._fullLayout && window.Plotly && Plotly.Plots) {Plotly.Plots.resize(el); } }')
                    plot.locator('.svg-container').first.wait_for(timeout=plotly_timeout)
                    page.wait_for_timeout(350)
                except Exception:
                    print(f'AVISO: gráfico {name} {j+1} não foi renderizado. Tentarei incluir a captura.',file=sys.stderr)
                filename=f'{slug}-grafico-{j+1:02d}.png'
                if ensure_screenshot(plot,figdir/filename,min_width=700):
                    item['blocks'].insert(min(1,len(item['blocks'])),
                        {'file':filename,'tag':f'{slug}:graf:{j+1}',
                         'caption':f'{name}: representação gráfica da frente e das populações analisadas.'})
            problems.append(item)
            print(f'  {name}: {len(item["blocks"])} capturas.',flush=True)
        context.close();browser.close()
    if not problems or not any(x['blocks'] for x in problems):
        raise RuntimeError('Nenhuma tabela ou gráfico foi capturado.')
    write_package(target,problems,methodology,title,preface)
    # Bundle the converter itself for full repeatability.
    shutil.copyfile(Path(__file__),target/'gerar_mb_pendice.py') if Path(__file__).resolve() != (target/'gerar_mb_pendice.py').resolve() else None
    if preview and shutil.which('pdflatex'):
        pre=compile_preview(target)
    else:pre=None
    zipfile_path=target.parent/(target.name+'.zip')
    with zipfile.ZipFile(zipfile_path,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for f in sorted(target.rglob('*')):
            if f.is_file():z.write(f,f.relative_to(target.parent))
    print(f'Pronto: {zipfile_path}',flush=True)
    if pre:print(f'Prévia: {pre}',flush=True)
    return zipfile_path,pre


def main():
    ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--source',type=Path,default=default_source(),help='caminho do audit_report.html')
    ap.add_argument('--output',type=Path,default=Path.cwd()/'mb-pendice',help='pasta do apêndice')
    ap.add_argument('--chrome',help='caminho do executável do navegador Chromium/Chrome')
    ap.add_argument('--problems', default='DTLZ1,DTLZ2,DTLZ7,DPF', help='lista separada por vírgulas dos problemas a incluir; use DPF para o primeiro(s) DPF do relatório')
    ap.add_argument('--no-preview',action='store_true',help='não tentar compilar a prévia PDF')
    opt=ap.parse_args()
    try:build_package(opt.source,opt.output,chrome=opt.chrome,preview=not opt.no_preview,keep=opt.problems.split(","))
    except Exception as err:
        print(f'Falha na conversão: {type(err).__name__}: {err}',file=sys.stderr)
        raise SystemExit(1)

if __name__=='__main__': main()
