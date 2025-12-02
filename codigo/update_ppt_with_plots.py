from pathlib import Path
import shutil
import time

RAIZ = Path(__file__).resolve().parents[1]
ARQUIVO_ORIGINAL = RAIZ / '1764417446359_gamma_ppt.pptx'
PASTA_APRESENTACAO = RAIZ / 'apresentacao'
PASTA_PLOTS = RAIZ / 'resultados' / 'plots'

ARQUIVOS_PLOTS = [PASTA_PLOTS / 'time_vs_size.png', PASTA_PLOTS / 'cost_vs_size.png']


def principal():
    if not ARQUIVO_ORIGINAL.exists():
        print(f'Arquivo original não encontrado: {ARQUIVO_ORIGINAL}')
        return 1
    if not PASTA_APRESENTACAO.exists():
        PASTA_APRESENTACAO.mkdir(parents=True, exist_ok=True)
    ts = int(time.time() * 1000)
    caminho_backup = PASTA_APRESENTACAO / f'original_backup_{ts}.pptx'
    shutil.copy2(ARQUIVO_ORIGINAL, caminho_backup)
    print(f'Backup criado: {caminho_backup}')

    try:
        from pptx import Presentation
        from pptx.util import Inches
    except Exception as e:
        print('Erro ao importar python-pptx. Execute: pip install python-pptx')
        print(e)
        return 1

    prs = Presentation(str(ARQUIVO_ORIGINAL))

    def adicionar_slide_imagem(caminho_imagem: Path, texto_titulo: str = None):
        slide_layout = prs.slide_layouts[6] if len(prs.slide_layouts) > 6 else prs.slide_layouts[0]
        slide = prs.slides.add_slide(slide_layout)
        if texto_titulo:
            from pptx.util import Pt
            caixa_titulo = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), prs.slide_width - Inches(1.0), Inches(0.6))
            tf = caixa_titulo.text_frame
            tf.text = texto_titulo
            tf.paragraphs[0].font.size = Pt(24)
        left = Inches(0.5)
        top = Inches(1.0)
        max_width = prs.slide_width - Inches(1.0)
        slide.shapes.add_picture(str(caminho_imagem), left, top, width=max_width)

    adicionados = 0
    for img in ARQUIVOS_PLOTS:
        if img.exists():
            adicionar_slide_imagem(img, texto_titulo=img.stem.replace('_', ' ').title())
            print(f'Adicionado slide com: {img}')
            adicionados += 1
        else:
            print(f'Imagem não encontrada, pulando: {img}')

    saida_pptx = PASTA_APRESENTACAO / 'Apresentacao_Slides_updated.pptx'
    prs.save(str(saida_pptx))
    print(f'Salvo novo PPTX em: {saida_pptx} (slides adicionados: {adicionados})')
    return 0


if __name__ == '__main__':
    raise SystemExit(principal())
