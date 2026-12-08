# Quantos vídeos têm cada elemento da copy (inglês e espanhol), nas janelas de 3 semanas (17/11 a 05/12) e de 2 semanas (26/11 a 05/12).
import json, re
import pathlib as _pl; AQUI = str(_pl.Path(__file__).resolve().parent) + '/'   # o min.json fica nesta pasta
V = json.load(open(AQUI + 'min.json'))
EL = [
    ('a ameaça (dar as costas, pular, ignorar)', r"turn your back|turn their backs|scroll past|skip this|if you skip|ignore this|ignore the|ignored this|espalda|pasar este v[ií]deo|pasas este|pasaste|ignoras|ignorar"),
    ('o universo viu a sua fé', r"saw your faith|seen your faith|vio tu fe|ha visto tu fe|visto tu fe"),
    ('São Miguel', r"michael|miguel"),
    ('as correntes da escassez', r"chains|cadenas"),
    ('os 7 minutos', r"seven minutes|7 minutes|siete minutos|7 minutos"),
    ('mandar o vídeo para você mesma', r"to yourself|with yourself|envíate|envíalo a ti|mándate|contigo mism|a ti mism"),
    ('os selos (salvar, 2 toques)', r"\bseals?\b|sellos?\b"),
    ('o pedido de comentário', r"\bcomment|\bwrite\b|\btype\b|comenta|escribe"),
    ('a notícia de amanhã a tal hora', r"tomorrow (morning )?at|mañana a las|mañana por la mañana a las"),
    ('a leitura rápida que revela se você é uma delas', r"quick,? (free )?reading|lectura rápida|lectura r[aá]pida"),
    ('a virada da frequência', r"frequency|frecuencia"),
    ('o "keep your mouth shut" / "no digas"', r"keep your mouth shut|mouth shut|boca cerrada|no digas ni una palabra|don't say a word"),
    ('a mulher deitada com o celular', r"lying (down|back|in bed)|acostada"),
    ('as letras do nome', r"name (starts|begins) with|nombre empieza|nombre comienza"),
    ('o parente no céu', r"in heaven|en el cielo"),
    ('a loteria', r"lottery|lotería"),
    ('o "I know it sounds ridiculous"', r"sounds ridiculous|parece ridículo|suena ridículo"),
]
def janela(fontes):
    return [v for v in V if v['fonte'] in fontes]
J3 = janela({'17/11-claire', '20/11-aluno', '23/11', '26/11', '29/11', '03/12', '05/12'})
J2 = janela({'26/11', '29/11', '03/12', '05/12'})
for nome, J in (('3 semanas (17/11 a 05/12)', J3), ('2 semanas (26/11 a 05/12)', J2)):
    J = [v for v in J if len(v['texto'].split()) > 150]   # só vídeos de venda falados (tira os curtos de engajamento)
    print(f'== {nome}: {len(J)} vídeos falados de mais de 150 palavras')
    for el, rx in EL:
        n = sum(1 for v in J if re.search(rx, v['texto'], re.I))
        print(f'  {n:3d} ({round(100*n/len(J))}%)  {el}')
