"""Idiomas dos vídeos: pt (padrão), en, es, ar. Textos fixos da tela, separador decimal, direção e voz-guia.
No spec, qualquer texto pode ser um dicionário por idioma: {"pt": "...", "en": "...", "es": "...", "ar": "..."} — resolver() escolhe."""
IDIOMAS = ('pt', 'en', 'es', 'ar')
L = {
    'pt': dict(tag='Entenda o mercado <em>pelos seus fundamentos.</em>', cta='SALVA ESSE VÍDEO', aviso='valores ilustrativos', cen='CENÁRIO', dec=',', dir='ltr', voz=('pm_alex', 'pt-br')),
    'en': dict(tag='Understand the market <em>through its fundamentals.</em>', cta='SAVE THIS VIDEO', aviso='illustrative values', cen='SCENARIO', dec='.', dir='ltr', voz=('am_michael', 'en-us')),
    'es': dict(tag='Entiende el mercado <em>por sus fundamentos.</em>', cta='GUARDA ESTE VIDEO', aviso='valores ilustrativos', cen='ESCENARIO', dec=',', dir='ltr', voz=('em_alex', 'es')),
    'ar': dict(tag='افهم السوق <em>من أساسياته.</em>', cta='احفظ هذا الفيديو', aviso='قيم توضيحية', cen='السيناريو', dec='.', dir='rtl', voz=None),
}
def resolver(o, idioma):
    if isinstance(o, dict):
        if o and set(o) <= set(IDIOMAS): return o.get(idioma, o.get('pt', next(iter(o.values()))))
        return {k: resolver(v, idioma) for k, v in o.items()}
    if isinstance(o, list): return [resolver(v, idioma) for v in o]
    return o
def css(idioma):
    if L[idioma]['dir'] != 'rtl': return ''
    return """
html:root{--display:'Cairo Variable','Inter Tight Variable',sans-serif;--mono:'Cairo Variable','JetBrains Mono Variable',monospace}
#stage{font-family:var(--display)} #stage svg{direction:ltr} #stage svg text{font-family:'Cairo Variable','JetBrains Mono Variable',monospace}
#stage,#stage *{letter-spacing:0!important;word-spacing:0!important}
#blocos,#caps,#tag,#cta,#aviso,#tema,#serie,.ato,#card,#chip{direction:rtl}
#stage h1{line-height:1.22!important} #caps p{line-height:1.3!important} .rg{border-left:0!important;border-right:6px solid #C2AF7A;line-height:1.3!important}
.kick,.bl,.pt,#serie,#aviso{font-weight:700}
"""
