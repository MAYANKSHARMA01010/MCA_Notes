from pathlib import Path
import json,hashlib,shutil,csv
base=Path('/Users/mayanksharma/Downloads/MCA')
source=Path('/Users/mayanksharma/Documents/Codex/2026-11-27/https-my-newtonschool-co-course-sx5b8etfa244/outputs')
manifest=json.loads((source.parent/'work/manifest.json').read_text())
names=[
'Course_Introduction_and_Boolean_Algebra',
'Logic_Minimisation_and_Universal_Gates',
'Combinational_Building_Blocks_Part_1',
'Combinational_Building_Blocks_Part_2',
'Number_Systems_and_Twos_Complement',
'Latches_Flip_Flops_and_Timing_Part_1',
'Latches_Flip_Flops_and_Timing_Part_2',
'Registers_Counters_and_State_Machines_Part_1',
'Counters_Additional_Notes',
'Registers_Counters_and_State_Machines_Part_2',
'Register_Files_and_Finite_State_Machines',
'SRAM_DRAM_and_the_Memory_Stack',
'Introduction_to_Computer_Architecture',
'Von_Neumann_and_Harvard_Architectures',
'CISC_and_RISC',
'Registers_and_Instruction_Formats',
'MIPS_Instruction_Encoding_Reference',
'C_to_MIPS_Translation',
'Fetch_Decode_Execute_and_Single_Cycle_Datapath',
'Five_Stage_Pipeline_Datapath_and_Registers',
'Pipeline_Hazards_and_Forwarding',
'Control_Hazards_Branch_Prediction_and_Performance',
'The_Memory_Wall_DRAM_and_Locality',
'Cache_Organisation_and_Associativity',
'Replacement_Write_Policies_and_Multilevel_AMAT',
'Virtual_Memory_Pages_Page_Tables_and_TLBs',
'Power_Wall_Multicore_and_MESI_Part_1',
'Power_Wall_Multicore_and_MESI_Part_2',
]
assert len(names)==len(manifest)==28
lecture=base/'Lecture';practice=base/'Practice'
existing={hashlib.sha256(p.read_bytes()).hexdigest():p for p in lecture.glob('*.pdf')}
plan=[]
for i,(entry,title) in enumerate(zip(manifest,names),1):
 src=existing.get(entry['sha256'],source/'lecture-notes'/entry['file'])
 dest=lecture/f'{i:03d}.{title}.pdf'
 assert src.is_file(),src
 assert not dest.exists(),dest
 assert hashlib.sha256(src.read_bytes()).hexdigest()==entry['sha256']
 plan.append((src,dest,entry))
practice_moves=[(source/'MCA-36-Hard-Numericals-Questions.pdf',practice/'001.Hard_Numericals_36_Questions.pdf'),(source/'MCA-36-Hard-Numericals-Solutions.pdf',practice/'002.Hard_Numericals_36_Worked_Solutions.pdf')]
for src,dest in practice_moves:assert src.is_file() and not dest.exists()
# All names and hashes validated before changing files.
practice.mkdir(exist_ok=True)
records=[]
for src,dest,entry in plan:
 shutil.move(str(src),str(dest))
 assert hashlib.sha256(dest.read_bytes()).hexdigest()==entry['sha256']
 records.append(dict(number=dest.name[:3],filename=dest.name,portal_lecture=entry['portal_lecture'],pages=entry['pages'],original_download=entry['file'],sha256=entry['sha256']))
for src,dest in practice_moves:
 before=hashlib.sha256(src.read_bytes()).hexdigest();shutil.move(str(src),str(dest));assert hashlib.sha256(dest.read_bytes()).hexdigest()==before
with (lecture/'Lecture_Index.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
assert len(list(lecture.glob('*.pdf')))==28
assert len({hashlib.sha256(p.read_bytes()).hexdigest() for p in lecture.glob('*.pdf')})==28
print('Verified: 28 unique lecture PDFs, sequentially named 001-028; 2 practice PDFs moved.')
print('Existing 12 lecture files renamed; 16 new lecture files moved in. All file hashes preserved.')
for p in sorted(lecture.glob('*.pdf')):print(p.name)
