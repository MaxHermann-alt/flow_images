sb_ch=[f'{c[0]} | {c[1]} | {c[2]} | {c[3]} | Title "{c[4]}", line "{c[5]}" | {c[6]}' for c in CH]
d={'sb':{'char':{'sets':sb_ch,'motives':[f'{c[0]} | {c[1]} and title word {c[4]}' for c in CH],'palettes':[c[6] for c in CH],'title_words':[c[4] for c in CH],'lines':[c[5] for c in CH],'kind':[c[7] for c in CH]},
          'env':{'sets':[' | '.join(e) for e in EN],'motives':[f'{e[0]} | {e[1]}' for e in EN],'palettes':[e[4] for e in EN]}},
   'rw':{'full':RW,'motives':[' | '.join(r[1:5]) for r in RW],'palettes':[r[5] for r in RW],'boards':[r[0] for r in RW]},
   'qa':{'full':QA,'motives':[' | '.join(r[1:5]) for r in QA],'palettes':[r[5] for r in QA],'boards':[r[0] for r in QA]}}
assert len(CH)==10 and len(EN)==10 and len(RW)==20 and len(QA)==20
json.dump(d,open('t0101a-sets.json','w'),ensure_ascii=False,indent=0)
print('ok')
