from pathlib import Path
import sys,html,json,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Table,TableStyle,KeepTogether,Preformatted
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.pagesizes import A4
from content_amat import items
old=Path('/Users/mayanksharma/Documents/Codex/2026-11-27/https-my-newtonschool-co-course-sx5b8etfa244/work')
helpers=(old/'build.py').read_text().split('styles=getSampleStyleSheet()',1)[1].split('def cover(kind):',1)[0]
exec('styles=getSampleStyleSheet()'+helpers)
base=Path('/Users/mayanksharma/Downloads/MCA')
def footer(canvas,doc):
 canvas.saveState();canvas.setStrokeColor(colors.HexColor('#c8d7df'));canvas.line(margin,38,W-margin,38);canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor('#526a7c'));canvas.drawString(margin,25,'CONTEST 2 / AMAT + CONVERSIONS / 36 QUESTIONS');canvas.drawRightString(W-margin,25,str(doc.page));canvas.restoreState()
def intro(answer):
 s=[P('MCA / CONTEST 2 / FOCUSED PRACTICE','Topic'),P('AMAT & conversions','TitleBig'),P('36 questions - '+('worked solutions' if answer else 'question booklet'),'Sub')]
 for t in [
 'Q01-Q18: all distinct AMAT and directly related conversion/line-utilisation numerical blocks found in the two relevant lecture PDFs. Both worked examples and end-of-lecture questions are included. Repeated examples are merged with both locations noted.',
 'Q19-Q24: relevant AMAT, cache-performance and conversion problems from the existing 36-question Contest 2 practice set. Their original question numbers are cited.',
 'Q25-Q36: 12 new hard problems covering three/four levels, mixed clocks and time units, inverse targets, cumulative versus incremental latency, global versus local rates, write-backs and CPU-time conversion.',
 'Sources: Lecture/023.The_Memory_Wall_DRAM_and_Locality.pdf; Lecture/025.Replacement_Write_Policies_and_Multilevel_AMAT.pdf; Practice/Questions/001.Contest_2_Numerical_Questions.pdf. Source page numbers below mean actual PDF pages, not printed slide numbers.'
 ]:s.append(P(t,'SmallText'))
 s += [Spacer(1,10),P('Pehle yeh rules yaad rakho','QTitle')]
 for t in [
 'Clock(ns)=1/f(GHz); cycles=time(ns) x f(GHz). DRAM CAS(ns)=CL x1000 / actual DRAM clock(MHz). DDR transfer-rate labels actual clock se different ho sakte hain.',
 'One level: A=H1+m1P. Three levels: A=H1+m1[H2+m2(H3+m3P)]. Four levels: A=H1+m1[H2+m2{H3+m3(H4+m4P)}]. Inside se outside solve karo.',
 'Every lookup time is incremental unless a question explicitly says TOTAL/cumulative. Miss penalty is EXTRA. Nested expressions use LOCAL miss rates. Global DRAM fraction is the product of all local miss rates.',
 'All penalties add serially unless explicit overlap/hiding is given. Base CPI that includes hits must not pay lookup time again. TLB effective access time (EAT) is a separate model and is not mixed into this AMAT sheet.',
 'Answers show mathematical expected times; fractional average CPU cycles are allowed. A hardware question requiring whole-cycle rounding must say so. Data-transfer bandwidth is decimal bytes/ns or GB/s as specified.'
 ]:s.append(P(t,'SmallText'))
 return s+[PageBreak()]
for answer,path in [(False,base/'Practice/Questions/002.AMAT_All_PDF_Questions_and_Hard_Multilevel.pdf'),(True,base/'Practice/Answers/002.AMAT_Worked_Solutions.pdf')]:
 story=intro(answer)
 for p in items:
  if p['n']>1 and (answer or p['n']%2==1):story.append(PageBreak())
  section='FROM LECTURE PDFs' if p['n']<=18 else 'EXISTING PRACTICE' if p['n']<=24 else 'NEW / HARD MULTILEVEL'
  story += [P(f"{p['n']:02d} / {section}",'Topic'),P(p['title'],'QTitle'),P('Source: '+p['source'],'SmallText')]
  story += textblocks(p['s'] if answer else p['q'])
  if not answer:story.append(Spacer(1,24))
 SimpleDocTemplate(str(path),pagesize=A4,rightMargin=margin,leftMargin=margin,topMargin=46,bottomMargin=51,title='Contest 2 AMAT - '+('Worked solutions' if answer else 'Questions'),author='MCA Practice').build(story,onFirstPage=footer,onLaterPages=footer)
 print(path)
(base/'work/amat/question_data.json').write_text(json.dumps(items,indent=2))
