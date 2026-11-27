from pathlib import Path
import hashlib,shutil,csv
from pypdf import PdfReader
base=Path('/Users/mayanksharma/Downloads/MCA');lab=base/'Lab';downloads=base.parent
files=[
(1,'a594b535cfa44ed1aa18f4348b6e4bf7.pdf','Verilog_Setup_and_Basic_Gate_Implementation'),
(2,'4691f8489d4b446dafc588bbecfed3e3.pdf','Logic_Minimisation_and_Universal_Gates'),
(3,'2e6879a255c34ef2b635555ad61f4d0f.pdf','Combinational_Circuits'),
(4,'2cd5e5caee3e4e33871c246428f600d1.pdf','Half_Adder_Full_Adder_and_Ripple_Carry_Adder'),
(5,'a0a92e7255cb45de984b399e7b6b494f.pdf','Adder_Subtractor_Twos_Complement_and_Overflow'),
(6,'2831feb332a7451eaa56732abaeb19ae.pdf','Latches_and_Flip_Flops_Part_1'),
(7,'84343bb61bf8436c97edb680f9ee4c8a.pdf','Latches_Flip_Flops_Clock_and_Timing_Part_2'),
(8,'da539d65cccc496bb3d8e8c5825c93b7.pdf','Shift_Registers_and_Counters'),
(11,'Lab8_Sequence_Detector_FSMs.pdf','Sequence_Detector_FSMs_Moore_and_Mealy'),
(13,'Lab11_MIPS_Assembly.pdf','MIPS_Assembly_1_Machine_Arithmetic_and_Memory'),
(14,'Lab12_MIPS_Arrays.pdf','MIPS_Assembly_2_Memory_and_Arrays'),
(15,'Lab13_MIPS_Branching.pdf','MIPS_Assembly_3_Branching_and_Loops'),
(16,'MCA_Factorial_Fibonacci_Iterative.pdf','MIPS_Factorial_and_Fibonacci_Iterative'),
]
ids=['6vky7ga7cq8l','s8z9s8w994st','x66eoqr0pe1k','684hkyoqatix','ni47q4oj7dp1','lbzjcwgy9lj4','2lv27rg88ux5','x21vwkmui9ao','aetkad7eomsv','j0e5wpl0qw3l','0g074tgawxfq','yh7b8n7h1ij1','h5vnpdgvkkej','d7e7w48ytifn','gmxzun7nybwy','8x535n63qsx5','at1v377qfkky','bcb6tzc9ir5r','4dimjbs5jcxh','cxpek4hg2k53','wn2jkjbt7o26','g5thhl3sdry1','txf8fm5arcr2','6yrcbspron9j','zcyjtvh2se7j','q076nvu99m6t','koa4pf5f8udm']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
existing={sha(p):p for p in lab.glob('*.pdf')}
plan=[]
for i,(session,original,title) in enumerate(files,1):
 downloaded=downloads/original;digest=sha(downloaded);src=existing.get(digest,downloaded);dst=lab/f'{i:03d}.{title}.pdf'
 assert src.is_file() and not dst.exists(),(src,dst)
 pages=len(PdfReader(src).pages)
 plan.append((session,original,src,dst,digest,pages))
for session,original,src,dst,digest,pages in plan:
 shutil.move(str(src),str(dst));assert sha(dst)==digest
rows=[]
for session in range(1,28):
 found=[p for p in plan if p[0]==session]
 record=dict(portal_session=session,status='PDF available' if found else 'Instructor notes not available',filename=found[0][3].name if found else '',pages=found[0][5] if found else '',original_download=found[0][1] if found else '',sha256=found[0][4] if found else '',portal_url=f'https://my.newtonschool.co/course/eb25d40b6l12/lecture/{ids[session-1]}?lectureTab=lecture_notes')
 rows.append(record)
with (lab/'Lab_Index.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
assert len(list(lab.glob('*.pdf')))==13
assert len(set(sha(p) for p in lab.glob('*.pdf')))==13
print('Verified 13 unique PDFs;',sum(p[5] for p in plan),'pages. 8 existing renamed; 5 new added.')
for p in sorted(lab.glob('*.pdf')):print(p.name)
