from pathlib import Path
import sys,re,shutil,html
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Table,TableStyle,KeepTogether,Preformatted
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.pagesizes import A4
old=Path('/Users/mayanksharma/Documents/Codex/2026-11-27/https-my-newtonschool-co-course-sx5b8etfa244/work')
sys.path.insert(0,str(old))
from content import problems
helpers=(old/'build.py').read_text().split('styles=getSampleStyleSheet()',1)[1].split('def cover(kind):',1)[0]
exec('styles=getSampleStyleSheet()'+helpers)
changes={
1:[('Explain any impossible target.','Report any target that has no finite solution.')],
2:[('Prove the minimum possible clock period and give one partition.','Find the minimum possible clock period and give one partition.')],
4:[('Justify a feasible schedule rather than using a stage-count speedup.','Also give completion times for loads 1, 2 and 12 in both configurations.')],
6:[('Prove the cycle count is minimal under single issue.','Find the minimum cycle count under single issue.')],
7:[('Explain why WAR and WAW do not require interlocks in this in-order five-stage machine.','State the number of WAR and WAW stall cycles required in this in-order five-stage machine.')],
12:[('and interpret the ranking.','and the runtime speedup of B over A.')],
15:[('Explain mapping and reuse, rather than assuming that any spatial locality is enough.','Give miss rates for all three traversals and the column-to-row miss-count ratio.')],
18:[('Explain why blindly subtracting total miss counts fails here.','Also calculate two-way misses minus fully associative misses.')],
20:[('Explain why the shifted arrays do not evict data before its final use.','Give the miss rate for each configuration.')],
21:[('Identify the anomaly and explain which capacity comparisons have a monotonic guarantee.','Calculate the change in misses when capacity rises from three to four for each policy.')],
26:[("Translate the same VA there and explain the role of an ASID in retaining both translations.","Translate the same VA there and calculate the difference between the two physical addresses.")],
32:[('Explain whether either is the full runtime.','Report both bounds separately.')]
}
for n,pairs in changes.items():
 for a,b in pairs:
  assert a in problems[n-1]['q'],(n,a)
  problems[n-1]['q']=problems[n-1]['q'].replace(a,b)
# Add explicit numerical results for newly requested quantities.
problems[3]['s']+='\nCompletion times for loads 1, 2 and 12: one dryer [90,130,530] minutes; two dryers [90,120,420] minutes.'
problems[6]['s']+='\nWAR stall cycles=0; WAW stall cycles=0 in both forwarding configurations.'
problems[11]['s']+='\nRuntime speedup of B over A=0.5/0.5=1.'
problems[14]['s']+='\nTiled miss rate=256/4096=6.25%. Column-to-row miss-count ratio=4096/256=16.'
problems[17]['s']+='\nThe requested difference is 8-10=-2 misses.'
problems[19]['s']+='\nMiss rates: original direct-mapped=100%; shifted direct-mapped=6.25%; original two-way=6.25%.'
problems[20]['s']+='\nCapacity-increase deltas (four-slot minus three-slot): FIFO=+1, LRU=-2, OPT=-1 miss.'
problems[25]['s']+='\nPhysical-address difference=0x0ABCDABC-0x00123ABC=0x0AAAA000.'
base=Path('/Users/mayanksharma/Downloads/MCA/Practice')
(base/'Questions').mkdir(parents=True,exist_ok=True)
(base/'Answers').mkdir(parents=True,exist_ok=True)

def footer(canvas,doc):
 canvas.saveState();canvas.setStrokeColor(colors.HexColor('#c8d7df'));canvas.line(margin,38,W-margin,38);canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor('#526a7c'));canvas.drawString(margin,25,'CONTEST 2 / NUMERICAL PRACTICE / 36 PROBLEMS');canvas.drawRightString(W-margin,25,str(doc.page));canvas.restoreState()

def intro(kind):
 story=[Spacer(1,30),P('MCA / CONTEST 2','Topic'),P('Numerical practice','TitleBig'),P('36 challenging problems - '+kind,'Sub'),P('Strictly aligned to the Contest 2 syllabus: pipelining, hazards, prediction and performance, DRAM and locality, cache organisation, replacement and write policies, virtual memory, multicore and MESI.'),P('All question tasks require numerical results, execution schedules, address calculations, or state/traffic traces. There are no standalone theory essays. Solutions include the reasoning needed to derive and check each result.'),Spacer(1,16),P('Coverage','QTitle')]
 for r,t in [('01-04','Pipeline timing, registers and throughput'),('05-08','Stalls, forwarding and instruction scheduling'),('09-12','Prediction, CPI, IPC, MIPS and Amdahl'),('13-16','DRAM, latency, locality and AMAT'),('17-20','Cache address fields, associativity and conflicts'),('21-24','Replacement, writes, multi-level AMAT and probability'),('25-28','Page tables, translation, TLBs and page faults'),('29-33','Power scaling, multicore, MESI and coherence traffic'),('34-36','Combined numerical design challenges')]:story.append(P(r+'  '+t,'SmallText'))
 story += [Spacer(1,12),P('Source: Syllabus/003.Contest_2_Syllabus.pdf. This edition adapts the earlier 36-problem set to a numerical-only question format. Use matching question numbers across all files.','SmallText'),PageBreak(),P('Calculation conventions','TitleBig')]
 for t in [
 'KiB/MiB/GiB/TiB are powers of two. GB/s is decimal. Addresses are byte addresses. Cache capacity counts data only unless otherwise stated.',
 'Q5-Q7 use a single-issue, in-order IF-ID-EX-MEM-WB pipeline. WB writes in the first half-cycle; ID reads in the second. An ID read can see a same-cycle WB write. Stage outputs are available at the end of their stage.',
 'Full forwarding supplies EX inputs from EX/MEM and MEM/WB. Store data is also forwarded in EX. No same-cycle MEM-to-EX path exists, so an immediate load-use dependence needs one stall.',
 'For finite five-stage sequences, include four fill/drain cycles and count the final instruction through its WB/pass-through slot. The common model has no branch delay slots. Basic branches resolve in MEM with a three-cycle error penalty; explicit question assumptions override this.',
 'A local miss rate is conditional on reaching that level. Lookup times are incremental. Base CPI may already include hit time. Add stalls only as specified; no overlap is assumed unless explicitly allowed.',
 'Cold caches/TLBs are stated explicitly. LRU updates on hits and misses; FIFO only on insertion. Each MESI and page-fault question defines its own accounting conventions.',
 'Write the unit with every intermediate result. For traces, decide the hit/miss or prediction using the state BEFORE updating it. Several questions intentionally make a lower miss rate or higher IPC a misleading guide to total runtime.'
 ]:story.append(P(t))
 story += [Spacer(1,15),P('Suggested practice order','QTitle'),P('Attempt 4-6 questions per sitting, then check the worked solutions. For a final mixed challenge, solve Q34-Q36 without opening the answer file. The first two sections establish exact timing before the later multi-topic problems.') ,PageBreak()]
 return story

def build(mode,path):
 if mode=='combined':
  styles['TextMain'].fontSize=10
  styles['TextMain'].leading=13
  styles['TextMain'].spaceAfter=7
  styles['TableCellX'].fontSize=8.5
  styles['TableCellX'].leading=11
 story=intro({'questions':'questions only','answers':'worked answers','combined':'questions with worked solutions'}[mode])
 for p in problems:
  if p['n']>1 and (mode!='questions' or p['n']%2==1):story.append(PageBreak())
  story += [P(f"{p['n']:02d} / {p['topic']}",'Topic'),P(p['title'],'QTitle')]
  if mode!='answers':story+=textblocks(p['q'])
  if mode=='combined':story += [Spacer(1,9),P('Worked solution','QTitle')]
  if mode!='questions':story+=textblocks(p['s'])
  if mode=='questions':story.append(Spacer(1,24))
 SimpleDocTemplate(str(path),pagesize=A4,rightMargin=margin,leftMargin=margin,topMargin=46,bottomMargin=51,title='Contest 2 - Numerical Practice - '+mode,author='MCA Practice').build(story,onFirstPage=footer,onLaterPages=footer)
paths=[('questions',base/'Questions/001.Contest_2_Numerical_Questions.pdf'),('answers',base/'Answers/001.Contest_2_Numerical_Worked_Answers.pdf'),('combined',base/'001.Contest_2_Numerical_Practice_With_Solutions.pdf')]
for mode,path in paths:build(mode,path);print(path)
archive=base/'Archive'
for oldname in ['001.Hard_Numericals_36_Questions.pdf','002.Hard_Numericals_36_Worked_Solutions.pdf']:
 src=base/oldname
 if src.exists():
  archive.mkdir(exist_ok=True);dst=archive/oldname;assert not dst.exists();shutil.move(str(src),str(dst))
