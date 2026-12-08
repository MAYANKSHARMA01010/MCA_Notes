from pathlib import Path
import html,json
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Table,TableStyle,Preformatted,KeepTogether
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
BASE=Path('/Users/mayanksharma/Downloads/MCA'); OUT=BASE/'output/pdf'; OUT.mkdir(parents=True,exist_ok=True)
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='Title2',fontName='Helvetica-Bold',fontSize=19,leading=23,spaceAfter=8))
styles.add(ParagraphStyle(name='Sub',fontName='Helvetica-Bold',fontSize=12,leading=15,spaceBefore=8,spaceAfter=8))
styles.add(ParagraphStyle(name='Body2',fontName='Helvetica',fontSize=10,leading=14,spaceAfter=6))
styles.add(ParagraphStyle(name='Small2',fontName='Helvetica',fontSize=8.7,leading=12,spaceAfter=5))
styles.add(ParagraphStyle(name='Code2',fontName='Courier',fontSize=8.8,leading=11,spaceBefore=4,spaceAfter=8,backColor=colors.HexColor('#f3f4f6'),borderPadding=7))
styles.add(ParagraphStyle(name='Cell2',fontName='Helvetica',fontSize=9,leading=12))
PAGES=[]; PAGE=[]; RAW=[]
def p(t,style='Body2'):
 PAGE.append(Paragraph(t,styles[style]));RAW.append(t.replace('<b>','').replace('</b>','').replace('<br/>','\n'))
def code(s):
 PAGE.append(Preformatted(s,styles['Code2']));RAW.append('```\n'+s+'\n```')
def table(rows,widths=None):
 cells=[[Paragraph(str(c),styles['Cell2']) for c in r] for r in rows]
 t=Table(cells,colWidths=widths,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8edf2')),('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.35,colors.HexColor('#b7c1cc')),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]));PAGE.append(t);PAGE.append(Spacer(1,7)); RAW.append('\n'.join(' | '.join(map(str,r)) for r in rows))
def q(n,title,body,marks): p(f'<b>Q{n}. {title}</b> <font color="#566575">[{marks} marks]</font>');p(body)
def new():
 global PAGE
 if PAGE:PAGES.append(PAGE)
 PAGE=[]
def save(name,kind):
 new(); story=[]
 for i,page in enumerate(PAGES):
  if i:story.append(PageBreak())
  story.extend(page)
 def footer(c,d):
  c.setStrokeColor(colors.HexColor('#b7c1cc'));c.line(42,39,A4[0]-42,39);c.setFont('Helvetica',8);c.setFillColor(colors.HexColor('#536170'));c.drawString(42,26,f'MCA 2026 | {kind} | Practice mock');c.drawRightString(A4[0]-42,26,str(d.page))
 doc=SimpleDocTemplate(str(OUT/name),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=36,bottomMargin=50,title='MCA End-Semester 2026 - '+kind,author='Course-material-based practice paper')
 doc.build(story,onFirstPage=footer,onLaterPages=footer)
 (OUT/(Path(name).stem+'.txt')).write_text('\n\n'.join(RAW))
mcqs=[
('The Boolean expression A + A\'B simplifies to:', ['A','A + B','AB','1'],'B'),
('A 2:1 MUX has select A, I0 = B and I1 = B\'. Its output is:', ['A AND B','A OR B','A XNOR B','A XOR B'],'D'),
('An 8-bit two\'s-complement addition gives 01100100 + 00110010. The stored result is:', ['10010110, -106, signed overflow','10010110, +150, no signed overflow','00010110, +22, signed overflow','10010110, -106, no signed overflow'],'A'),
('The minimum number of flip-flops for a binary-encoded mod-513 counter is:', ['8','9','10','513'],'C'),
('A register file has 16 registers, each 32 bits wide, all implemented with D flip-flops. Storage and address width per port are:', ['256 flip-flops; 4 bits','512 flip-flops; 5 bits','512 flip-flops; 4 bits','1024 flip-flops; 16 bits'],'C'),
('For a cross-coupled NOR SR latch with active-high inputs, the forbidden input is:', ['S=1, R=1','S=0, R=0','S=1, R=0','S=0, R=1'],'A'),
('Which statement correctly describes conventional SRAM and DRAM cells?', ['Both require periodic refresh','SRAM: 6T, no refresh; DRAM: 1T1C, refresh','SRAM: 1T1C; DRAM: 6T','DRAM reads never disturb stored charge'],'B'),
('Unified main memory with separate L1 instruction and data caches is closest to:', ['Pure Harvard','A machine without an ISA','Pure Von Neumann with one shared L1 path','Modified Harvard'],'D'),
('Which RISC-V extension provides compressed 16-bit instruction encodings?', ['M','A','C','F'],'C'),
('In MIPS32, andi $t0,$t1,0xFFFF uses which extension of its 16-bit immediate?', ['Zero extension','Sign extension','Sign extension only when bit 15 is zero','No extension; the ALU becomes 16-bit'],'A'),
('For sw in the basic single-cycle MIPS datapath, (RegWrite, MemWrite, ALUSrc) is:', ['(1,0,1)','(0,1,1)','(0,0,0)','(1,1,0)'],'B'),
('A modern x86 processor commonly handles its complex ISA instructions by:', ['Replacing its ISA with MIPS at runtime','Executing every instruction in exactly one cycle','Using no instruction decoder','Decoding them into simpler internal micro-operations'],'D'),
('In a five-stage pipeline with full EX-operand forwarding, lw followed immediately by an ALU instruction using the loaded value needs:', ['0 stalls','2 stalls','1 stall','3 stalls'],'C'),
('Both EX/MEM and MEM/WB match an ALU source register. Both contain valid ALU results and have RegWrite=1, destination nonzero. Which value wins?', ['EX/MEM, the newer value','MEM/WB, the older value','The register-file value','Either value is always equivalent'],'A'),
('A 2-bit saturating branch predictor starts in 01 (weakly not-taken). After one taken outcome, its next state and prediction are:', ['00; not-taken','10; taken','11; taken','01; not-taken'],'B'),
('A 32 KiB, 4-way cache has 64-byte lines and 32-bit byte addresses. (Tag, index, offset) widths are:', ['(17,9,6)','(18,8,6)','(20,6,6)','(19,7,6)'],'D'),
('Which write policy normally defers propagation of a dirty cache line to the next lower level until eviction, assuming no coherence intervention?', ['Write-through','No-write-allocate','Write-back','Write-around'],'C'),
('A TLB miss occurs, but the page-table entry is present and permits the access. What is required?', ['A page-table walk, with no page-in from disk','A disk page-in on every miss','A protection fault','Discarding the page offset'],'A'),
('With switched capacitance fixed, voltage becomes 0.9 times and frequency 0.8 times the original. Dynamic power becomes:', ['0.72 times','0.648 times','0.81 times','1.25 times'],'B'),
('Threads in one GPU warp take two different branch paths. Under the simple SIMT model, execution generally:', ['Completes both paths in the time of the shorter one','Converts every thread into a CPU core','Ignores one path','Runs the paths with masks, reducing active-lane utilisation'],'D')]
p('Modern Computer Architecture','Title2');p('END-SEMESTER 2026 - FINAL PRACTICE PAPER','Sub');p('<b>Time: 3 hours | Maximum marks: 100</b>')
p('Name: __________________________  Enrolment: ____________________','Small2')
p('<b>Instructions:</b> All of Section A is compulsory (40 marks). In Section B attempt any 4 of 6 questions (20 marks). In Section C attempt any 8 of 10 (40 marks). Write selected question numbers clearly. Show working for puzzles and numericals. For this mock, MCQs have one correct option and no negative marking. No bonus marks are added.','Small2')
p('Conventions: KiB = 1024 bytes; MiB = 2^20 bytes. Memory is byte-addressed. MIPS questions use no branch/load delay slots. Assume no arithmetic overflow unless asked. Any additional assumptions are stated in the question.','Small2')
p('SECTION A1 | Multiple-choice questions | 20 x 1 = 20','Sub')
for i,(stem,opts,ans) in enumerate(mcqs[:10],1):
 p(f'<b>{i}.</b> '+html.escape(stem),'Small2');p(' &nbsp;&nbsp; '.join(f'<b>{chr(65+j)})</b> '+html.escape(o) for j,o in enumerate(opts)),'Small2')
new();p('SECTION A1 | Multiple-choice questions (continued)','Sub')
for i,(stem,opts,ans) in enumerate(mcqs[10:],11):
 p(f'<b>{i}.</b> '+html.escape(stem));p(' &nbsp;&nbsp; '.join(f'<b>{chr(65+j)})</b> '+html.escape(o) for j,o in enumerate(opts)),'Small2')
new();p('SECTION A2 | Puzzles | 4 x 2 = 8','Sub')
q(21,'Feedback shift-register trace','A 4-bit register starts at Q3Q2Q1Q0 = 1010. On each rising edge, the new state is {b XOR old Q0, old Q3, old Q2, old Q1}. Apply input bits 1, 1, 0, 1 in that order. Give the state after each edge. Each correct state carries 0.5 mark.',2)
q(22,'LRU puzzle','An initially empty, fully associative cache has 3 lines and uses LRU. The block-reference sequence is 0, 1, 0, 2, 1, 3, 0, 1. Find (a) total misses [1] and (b) final contents ordered LRU to MRU [1].',2)
q(23,'Two-level AMAT','L1 lookup takes 1 cycle with miss rate 10%. L2 lookup adds 8 cycles with local miss rate 25%. A miss in L2 adds 80 cycles for memory. Accesses are sequential. Find (a) AMAT in cycles [1] and (b) the percentage of CPU references reaching memory [1].',2)
q(24,'MESI state puzzle','Two write-back caches initially hold X in I; memory X=0. Operations complete in order: C0 reads X; C1 reads X; C0 writes X=7; C1 reads X. Use basic MESI with write-back to memory on a snooped read of an M line. Give (a) final states (C0,C1) [1] and (b) the value returned by the last read and final memory value [1].',2)
p('SECTION A3 | Match the following | 3 x 4 = 12','Sub')
p('For each set, write four pairs, e.g. 1-c. Each correct pair carries 1 mark. Each right-hand entry is used once.','Small2')
p('<b>Q25. Digital blocks and state machines [4]</b>')
table([['Column I','Column II'],['1. Decoder','a. Output depends on state and current input'],['2. Multiplexer','b. Adds two bits and a carry-in'],['3. Full adder','c. Binary code to one-hot outputs'],['4. Mealy FSM','d. Selects one of several data inputs']],[215,296])
p('<b>Q26. ISA and processor concepts [4]</b>')
table([['Column I','Column II'],['1. Load/store ISA','a. Holds a fetched instruction and its PC+4'],['2. IF/ID register','b. Callee preserves it if used'],['3. Branch target buffer','c. Only loads and stores access data memory'],['4. MIPS $s0','d. Caches a predicted branch target']],[215,296])
p('<b>Q27. Memory and parallelism [4]</b>')
table([['Column I','Column II'],['1. Temporal locality','a. One instruction operates on multiple data lanes'],['2. Write-allocate','b. Reuse of the same address soon'],['3. SIMD','c. Grid of multiply-accumulate cells with local data flow'],['4. Systolic array','d. Fetch a cache line on a write miss']],[215,296])
new();p('SECTION B | Coding / Debugging | Attempt any 4 of Q28-Q33','Sub');p('Each question carries 5 marks. Verilog answers may use Verilog-2001. MIPS pseudo-instructions li, move and mul are allowed; equivalent base-instruction solutions are accepted.','Small2')
q(28,'Write a 4-bit add/subtract unit','Write a complete combinational Verilog module with 4-bit inputs a,b; input sub; 4-bit output result; and 1-bit outputs carry, overflow. sub=0 selects a+b; sub=1 selects a-b using a + (b XOR {4{sub}}) + sub. Preserve the fifth bit as carry; on subtraction it indicates no unsigned borrow. overflow must indicate signed overflow. Marks: ports/widths [1], arithmetic and carry [2], overflow [2].',5)
q(29,'Debug and trace a shift register','The module is intended to shift d into q[0] on each rising clock edge, with old q[0] moving to q[1] and old q[1] to q[2]. Find the fault and explain its effect [2], rewrite the clocked block [2], and give q[2:0] after three edges carrying d=1,0,1, starting from reset [1].',5)
code("""module shift3(input wire clk, rst, d, output reg [2:0] q);
  always @(posedge clk) begin
    if (rst) q = 3'b000;
    else begin
      q[0] = d;
      q[1] = q[0];
      q[2] = q[1];
    end
  end
endmodule""")
q(30,'Write a synchronous mod-10 counter','Write a complete Verilog module with clk, active-high synchronous rst, enable en, and output reg [3:0] q. Reset has highest priority and sets q=0. With en=1, count 0 through 9 then wrap to 0. With en=0, hold. If q is in an unused state 10-15, recover to 0 on the next enabled edge. Marks: interface/reset [1], count/wrap [2], hold/recovery [1], proper sequential assignments [1].',5)
new();p('SECTION B | Coding / Debugging (continued)','Sub')
q(31,'Debug an array-sum function','Arguments: $a0 = aligned base of a signed 32-bit word array; $a1 = n, where n &gt;= 0. Return sum of A[0] through A[n-1] in $v0. The buggy code has two independent logic errors. Identify and explain both [2], write the corrected function [2], and give its return values for n=0 and for A={4,-3,7}, n=3 [1]. Assume valid array storage and no signed overflow.',5)
code("""sum_array:
  li   $v0, 0
  li   $t0, 0
Loop:
  slt  $t1, $t0, $a1
  bne  $t1, $zero, Done
  addu $t2, $a0, $t0
  lw   $t3, 0($t2)
  addu $v0, $v0, $t3
  addi $t0, $t0, 1
  j    Loop
Done:
  jr   $ra""")
q(32,'Iterative factorial in MIPS','Write a leaf function fact with n in $a0, 0 &lt;= n &lt;= 12, returning n! in $v0. Use an iterative loop, temporary registers and no syscalls. Handle 0! correctly. Marks: initialise accumulator [1], correct bounds and loop [2], multiplication/update [1], return and calling convention [1].',5)
q(33,'Instruction encoding and branch offset','(a) Encode lw $t2,-12($s1) into all I-format fields and one 8-digit hexadecimal machine word [3]. Use opcode(lw)=0x23, $s1=17 and $t2=10. (b) A beq instruction is at PC=0x00400020 and its target is 0x0040000C. Find its signed 16-bit immediate in decimal and hexadecimal [2]. All addresses are byte addresses.',5)
new();p('SECTION C | Subjective | Attempt any 8 of Q34-Q43','Sub');p('Each question carries 5 marks. Draw labelled diagrams/tables where requested. Numerical answers must show formula, substitution and units.','Small2')
q(34,'K-map and MUX implementation',"F(A,B,C,D) = sum m(0,2,5,7,8,10,13,15), with A as MSB. (a) Fill a 4-variable K-map in Gray-code order and show the largest groups [2]. (b) Derive a minimum SOP [1]. (c) Implement F with a 4:1 MUX using S1=A and S0=B: specify I0,I1,I2,I3 as functions of C,D [2].",5)
q(35,'Timing closure and memory cells','(a) A register-to-register path has maximum clock-to-Q 0.08 ns, maximum combinational delay 0.62 ns, and setup time 0.05 ns. Ignore skew. Find minimum clock period and maximum frequency [2]. (b) For the shortest path, minimum clock-to-Q is 0.03 ns, minimum logic delay is 0.02 ns, and hold time is 0.07 ns. Is hold satisfied? Find the minimum extra data-path delay required, and state whether lowering the clock frequency fixes the violation [2]. (c) State the conventional SRAM and DRAM cell structures and which needs refresh [1].',5)
q(36,'Single-cycle datapath and control','For sw $t2,12($s0): (a) draw or clearly trace the active datapath from instruction fetch through memory write, including base register, offset and store-data path [2]; (b) give Branch, MemtoReg, MemRead, MemWrite, ALUSrc, RegWrite and RegDst [2]; (c) explain why lw normally determines the clock period rather than sw [1]. Use X for a genuine don\'t-care. Assume MemtoReg=1 selects memory data, RegDst=1 selects rd, and ALUSrc=1 selects the extended immediate.',5)
q(37,'Pipeline hazards and scheduling','Use IF-ID-EX-MEM-WB, separate instruction/data memories, full EX-operand forwarding, load data available at end of MEM, and register write in first half/read in second half of a cycle. (a) Draw the execution chart and count cycles from first IF through final WB [3]. (b) Reorder the same five instructions to remove any load-use stall, preserving all results; give the new cycle count and justify the move [2].',5)
code("""lw   $t0, 0($s0)
add  $t1, $t0, $s1
sub  $t2, $t1, $s2
or   $t3, $s3, $s4
and  $t4, $t2, $t3""")
q(38,'Branch prediction and CPU performance','(a) A 2-bit saturating predictor starts at 01. States 00/01 predict N and 10/11 predict T. Increment for T and decrement for N, saturating at the endpoints. For N,T,T,N,N,T, show prediction and next state at each step and count mispredictions [3]. (b) In a separate long-run workload, base CPI=1, branches are 20%, misprediction rate among branches is 10%, and penalty is 3 cycles. At 2 GHz for 10^8 instructions, find CPI and CPU time. Ignore fill/drain and other stalls [2].',5)
new();p('SECTION C | Subjective (continued)','Sub')
q(39,'Cache address fields and placement','(a) A 16 KiB, 4-way cache has 32-byte lines and 32-bit byte addresses. Find lines, sets, offset bits, index bits and tag bits. Data capacity excludes metadata [2]. (b) Independently, compare two initially empty toy caches, each with 64 bytes of data and 16-byte lines: one direct-mapped; one 2-way set-associative with LRU. For byte addresses 0,64,0,16,80,16, show hit/miss per reference and total misses for each cache. Explain the difference [3].',5)
q(40,'Bonus-style memory-hierarchy design','A serial hierarchy has TLB lookup 0.3 ns, L1 lookup 1 ns/miss rate 10%, L2 incremental lookup 4 ns/local miss rate 25%, L3 incremental lookup 12 ns/local miss rate 50%, and additional DRAM service 80 ns. TLB misses on 2% of references and each adds a fixed 40 ns translation penalty. This penalty is separate from cache accesses; it causes no extra cache traffic. No overlap, page faults or write-backs occur.<br/>(a) Derive nested cache AMAT and add translation overhead [3]. (b) Remove L3, leaving other rates unchanged, with an L2 miss going directly to DRAM. Recompute effective AMAT [1]. (c) Which configuration meets a 4 ns target? Give its margin [1].',5)
q(41,'Virtual memory and TLB','A system uses 32-bit virtual addresses, 8 KiB pages and a flat page table with 8-byte entries. (a) Find page-offset bits, VPN bits, number of entries and table size in MiB [2]. (b) VPN 0x3 maps to physical frame 0xA. Translate VA 0x00006123 [1]. (c) Independently, TLB lookup takes 10 ns, hit ratio is 95%, and memory access is 80 ns with a single-level page table. There is no data cache, no overlap and no page fault. Find EAT [1]. (d) Explain why a TLB miss is not necessarily a page fault [1].',5)
q(42,'Coherence, atomicity and consistency','(a) Explain M,E,S,I in terms of ownership and dirty/clean status; identify the state permitting a silent clean-to-dirty write [2]. (b) Two threads each increment a shared counter once, initially 0. Show a load-add-store interleaving that produces 1 rather than 2, and name one hardware-supported way to make the increment atomic [2]. (c) Explain why coherent caches alone do not guarantee the required ordering between a data write and a later flag write to a different address; state how correct synchronisation supplies that ordering [1].',5)
q(43,'Amdahl, accelerators and security','(a) 75% of the original runtime is perfectly parallelisable. Find speedup with 6 identical cores and the limit with infinitely many cores. Ignore communication overhead [2]. (b) Choose CPU, GPU or TPU-style systolic accelerator for each: branch-heavy OS control; millions of independent pixel operations; large dense matrix multiplication. Give one reason per choice [1.5]. (c) Explain how transient/speculative execution can leave a cache-timing trace even when its architectural results are discarded. Distinguish the classic Spectre branch-misprediction mechanism from the classic Meltdown permission-check mechanism [1.5].',5)
p('<b>END OF QUESTION PAPER</b>','Sub')
save('MCA_EndSem_Final_Practice_Paper.pdf','Question paper')
# Separate key; never append it to the student paper.
PAGES=[];PAGE=[];RAW=[]
p('Answers & Marking Guide','Title2');p('MCA END-SEMESTER 2026 | Companion to final practice paper','Sub')
p('Use after completing the timed mock. This is a suggested rubric for newly composed questions, not an official university marking scheme. Award equivalent correct methods and carry forward arithmetic errors where the method remains valid. Maximum attempted score: A 40 + B 20 + C 40 = 100.')
p('Section A1 | MCQ key','Sub')
table([['Q','Key','Reason']]+[[str(i),ans,reason] for i,((stem,opts,ans),reason) in enumerate(zip(mcqs,[
"A + A'B = (A+A')(A+B) = A+B.","A'B + AB' is XOR.","100+50=150; 150-256=-106; equal positive signs produce negative result.","2^9=512 is insufficient; 2^10=1024.","16 x 32=512 storage bits; log2(16)=4 address bits.","Both NOR outputs are forced to zero.","Conventional SRAM uses feedback; DRAM uses capacitor charge.","Split L1 paths over unified main memory is modified Harvard.","C denotes the compressed extension.","Logical immediates andi/ori/xori are zero-extended.","Store writes data memory, uses an immediate, and does not write a register.","CISC instructions can decode into RISC-like internal micro-operations.","The dependent EX stage must wait for the load to finish MEM.","The later producer in program order supplies the newest value.","01 increments to 10; the MSB becomes 1. One miss can flip a WEAK state.","512 lines /4=128 sets; index=7, offset=6, tag=19.","Write-back marks dirty lines; coherence may force an earlier write-back.","Present translation is fetched from the page table in RAM.","Power ratio = 0.9^2 x 0.8 = 0.648.","Divergent paths execute under different lane masks."
]),1)],[28,36,447])
new();p('Section A2 | Puzzles','Sub')
p('<b>21.</b> States: 1101, 0110, 0011, 0001. Apply XOR using the old Q0 each time. [0.5 each]')
p('<b>22.</b> M,M,H,M,H,M,M,H: <b>5 misses</b> [1]. Final LRU to MRU: <b>3,0,1</b> [1]. Inserting block 3 evicts 0; reloading 0 evicts 2.')
p('<b>23.</b> AMAT = 1 + 0.10(8 + 0.25 x 80) = <b>3.8 cycles</b> [1]. Global memory-reference fraction = 0.10 x 0.25 = <b>2.5%</b> [1].')
p('<b>24.</b> State pairs: (E,I), (S,S), (M,I), <b>(S,S)</b> [1 for final pair]. Last read returns <b>7</b>; memory becomes <b>7</b> [0.5 each].')
p('Section A3 | Matching','Sub');p('<b>25:</b> 1-c, 2-d, 3-b, 4-a. <b>26:</b> 1-c, 2-a, 3-d, 4-b. <b>27:</b> 1-b, 2-d, 3-a, 4-c. [1 per pair]')
p('Coverage of the question pool','Sub')
table([['Syllabus module','Questions'],['Digital foundations','1-3, 25, 28, 34'],['Sequential circuits and memory','4-7, 25, 29-30, 35'],['Organisation and ISA','8-10, 12, 26, 31-33'],['Datapath and pipelining','11, 13-15, 26, 36-38'],['Memory hierarchy and virtual memory','16-18, 21-24, 27, 39-41'],['Multicore and modern systems','19-20, 27, 42-43']],[240,271])
p('Source alignment and scope','Sub')
p('The supplied endsem pattern controls the 100-mark structure and choices. Contest 1 and midsem inform digital-logic/ISA question style; the midsem bonus informs Q36. Contest 2 Sets A/B inform the pipeline, AMAT, cache and TLB numericals; the Contest 2 bonus informs Q40. Values and tasks were composed or adapted for a balanced mock, not asserted to be future exam questions.','Small2')
p('All six syllabus modules are represented across the question pool. Late topics in Q42 and Q43(c) rely primarily on the consolidated notes: the supplied late lecture decks do not fully cover the memory-consistency/security titles. Lab_Index.csv explicitly marks several instructor-note sessions unavailable; these are not treated as available PDFs. The existing worked practice packs are supplementary practice, not evidence of official endsem weighting.','Small2')
p('Primary files: Syllabus/004.End_Sem_2026_Pattern_Syllabus.pdf; Notes/MCA_EndSem_Notes.docx; Exam/001-006; Lecture/ PDFs; Lab/ available PDFs; Practice/Questions and Practice/Answers. The mock has no invented extra bonus section.','Small2')
new();p('Section B | Verilog solutions','Sub')
p('<b>28.</b> Explicitly extend operands so the carry is preserved. For subtraction, the sign relationship is tested using the effective second operand bx. Carry is independent of signed overflow.')
code("""module addsub4(
  input wire [3:0] a, b, input wire sub,
  output wire [3:0] result,
  output wire carry, overflow
);
  wire [3:0] bx;
  wire [4:0] full;
  assign bx = b ^ {4{sub}};
  assign full = {1'b0,a} + {1'b0,bx} + {4'b0000,sub};
  assign result = full[3:0];
  assign carry = full[4];
  assign overflow = (~(a[3] ^ bx[3])) & (a[3] ^ result[3]);
endmodule""")
p('Rubric: correct interface/widths [1]; conditional inversion [0.5], add carry-in [0.5], five-bit sum and result/carry extraction [1]; correct signed-overflow equation [2]. An equivalent addition/subtraction sign-test is accepted.','Small2')
p('<b>29.</b> Blocking assignments update q[0] before q[1] reads it, then q[1] before q[2] reads it. Thus all stages get the current d at each non-reset edge. [fault 1, effect 1]')
code("""always @(posedge clk) begin
  if (rst) q <= 3'b000;
  else begin
    q[0] <= d;
    q[1] <= q[0];
    q[2] <= q[1];
  end
end""")
p('Correct nonblocking updates including reset [2]. Correct trace is 001,010,101; final <b>101</b> [1]. Equivalent q &lt;= {q[1:0],d} is accepted.')
p('<b>30.</b> Reset is synchronous because rst is tested only at the rising clock edge.')
code("""module mod10(input wire clk, rst, en, output reg [3:0] q);
  always @(posedge clk) begin
    if (rst) q <= 4'd0;
    else if (en) begin
      if (q >= 4'd9) q <= 4'd0;
      else q <= q + 4'd1;
    end
  end
endmodule""")
p('Interface/synchronous reset [1]; increment and 9-to-0 wrap [2]; disabled hold and recovery for 10-15 [1]; nonblocking sequential assignments [1]. An explicit q&lt;=q hold is optional.','Small2')
new();p('Section B | MIPS solutions','Sub')
p('<b>31.</b> Error 1: bne exits when i&lt;n, rather than when i&gt;=n. Error 2: the word index is added as bytes without scaling by four. [1 each]')
code("""sum_array:
  li   $v0, 0
  li   $t0, 0
Loop:
  slt  $t1, $t0, $a1
  beq  $t1, $zero, Done
  sll  $t2, $t0, 2
  addu $t2, $a0, $t2
  lw   $t3, 0($t2)
  addu $v0, $v0, $t3
  addi $t0, $t0, 1
  j    Loop
Done:
  jr   $ra""")
p('Correct branch [1], scaled address [1]. Return n=0: <b>0</b>; A={4,-3,7}: <b>8</b> [0.5 each]. Equivalent pointer-stride solution accepted.','Small2')
p('<b>32.</b> The accumulator starts at 1, so n=0 returns 1 without entering the multiply body.')
code("""fact:
  li   $v0, 1
  li   $t0, 1
FLoop:
  slt  $t1, $a0, $t0       # n < i?
  bne  $t1, $zero, FDone
  mult $v0, $t0
  mflo $v0
  addi $t0, $t0, 1
  j    FLoop
FDone:
  jr   $ra""")
p('Initial value [1]; exit and complete range 1..n [2]; multiply/update [1]; return and no clobber of callee-saved registers [1]. mul is accepted. This leaf function has no need to save $ra.','Small2')
p('<b>33(a).</b> Fields: opcode 100011 | rs 10001 | rt 01010 | immediate 1111111111110100. Immediate -12 = 0xFFF4. Word: <b>0x8E2AFFF4</b>. [opcode/register fields 1, signed immediate 1, assembled word 1]')
p('<b>33(b).</b> immediate = (target - (PC+4))/4 = (0x0040000C - 0x00400024)/4 = -24/4 = <b>-6 = 0xFFFA</b>. [PC+4 and scaling 1, correct signed encoding 1]')
new();p('Section C | Digital logic, timing and datapath','Sub')
p('<b>34(a).</b> K-map rows AB and columns CD both follow 00,01,11,10. [correct map 1, quads 1]')
table([['AB / CD','00','01','11','10'],['00','1','0','0','1'],['01','0','1','1','0'],['11','0','1','1','0'],['10','1','0','0','1']],[111,100,100,100,100])
p('Corner quad {0,2,8,10}: B=0,D=0. Central quad {5,7,13,15}: B=1,D=1. <b>F = B\'D\' + BD</b> [1]. With AB as the select code, inputs are <b>I0=D\', I1=D, I2=D\', I3=D</b> [0.5 each]; A and C do not affect the function.')
p('<b>35(a).</b> Tmin = 0.08+0.62+0.05 = <b>0.75 ns</b> [1]. fmax = 1/0.75 ns = <b>1.333 GHz</b> [1].<br/><b>(b)</b> Hold arrival = 0.03+0.02 = 0.05 ns &lt; 0.07 ns, so violation is <b>0.02 ns</b>. Add at least 0.02 ns (20 ps) to the minimum data path [1]. Lowering frequency does not fix this same-edge hold requirement [1].<br/><b>(c)</b> SRAM 6T, no refresh; DRAM 1T1C, refresh [1].')
p('<b>36(a).</b> PC -&gt; instruction memory -&gt; decode; read rs=$s0 for the base and rt=$t2 for store data. Sign-extend immediate 12; ALUSrc selects it; ALU adds base+12; the result addresses data memory; register rt data goes to the memory write-data input. MemWrite performs the store. PC advances to PC+4. [fetch/address path 1, separate store-data path 1]')
table([['Signal','Value','Reason'],['Branch','0','No conditional branch'],['MemtoReg','X','Register write is disabled'],['MemRead','0','No data-memory read'],['MemWrite','1','Store word'],['ALUSrc','1','ALU receives the extended immediate'],['RegWrite','0','No register destination is written'],['RegDst','X','No register destination is written']],[110,50,351])
p('Control rubric [2]: 0.5 each for MemWrite, ALUSrc and RegWrite; 0.5 for the remaining four consistent entries. A fixed 0/1 on a genuine don\'t-care is harmless if the student explicitly notes it is ignored. <b>(c)</b> lw includes instruction fetch, register read, effective-address ALU, memory read and result selection/write-back; sw does not complete the load-to-register path. The clock must fit the longest supported path [1].','Small2')
new();p('Section C | Pipeline, prediction and cache','Sub')
p('<b>37(a).</b> One load-use bubble. Chart below uses ID* for a held decode stage. IF* marks a fetched instruction held behind the stall; MEM/WB results feed EX as needed.')
table([['Instruction','1','2','3','4','5','6','7','8','9','10'],['lw','IF','ID','EX','MEM','WB','','','','',''],['add','','IF','ID','ID*','EX','MEM','WB','','',''],['sub','','','IF','IF*','ID','EX','MEM','WB','',''],['or','','','','','IF','ID','EX','MEM','WB',''],['and','','','','','','IF','ID','EX','MEM','WB']],[71]+[44]*10)
p('Load-use stall and placement [1], later dependencies handled by forwarding [1], total <b>5+5-1+1 = 10 cycles</b> [1]. In particular, and receives t3 from EX/MEM and t2 from MEM/WB.')
p('<b>(b)</b> Order: lw; or; add; sub; and. The or uses only s3,s4 and writes t3; it can move ahead of add/sub without changing their operands or side effects. It fills the load-delay interval. All remaining RAW dependencies are forwarded. <b>9 cycles</b>. [legal move/reason 1, cycle count 1]')
p('<b>38(a).</b> Predictions are made using the state BEFORE the outcome updates it.')
table([['Step','State before','Predict','Actual','Next state','Result'],['1','01','N','N','00','Hit'],['2','00','N','T','01','Miss'],['3','01','N','T','10','Miss'],['4','10','T','N','01','Miss'],['5','01','N','N','00','Hit'],['6','00','N','T','01','Miss']],[40,100,65,65,100,100])
p('<b>4 mispredictions</b>. [state trajectory 1, predictions/results 1, total 1]<br/><b>(b)</b> CPI = 1 + 0.20 x 0.10 x 3 = <b>1.06</b> [1]. Time = 10^8 x 1.06 / (2 x 10^9) = <b>0.053 s = 53 ms</b> [1].')
p('<b>39(a).</b> Lines=16384/32=<b>512</b>; sets=512/4=<b>128</b> [1 together]. Offset=<b>5</b>, index=<b>7</b>, tag=32-5-7=<b>20</b> [1 together].<br/><b>(b)</b> Blocks are 0,4,0,1,5,1. Direct mapped: index = block mod 4. Two-way: index = block mod 2.')
table([['Byte address','0','64','0','16','80','16'],['Direct mapped','M','M','M','M','M','M'],['2-way LRU','M','M','H','M','M','H']],[130]+[63.5]*6)
p('Direct mapped: <b>6 misses</b>; 2-way: <b>4 misses</b>. Each trace/count [1]; explanation [1]: blocks 0/4 conflict in one direct-mapped line and blocks 1/5 in another. Two ways let each pair coexist; its four misses are first touches.','Small2')
new();p('Section C | Memory hierarchy and virtual memory','Sub')
p('<b>40(a).</b> Work from the bottom upwards. All miss rates are local; all service costs below a miss are incremental.')
code("""L3 service = 12 + 0.50(80) = 52 ns
L2 service =  4 + 0.25(52) = 17 ns
Cache AMAT =  1 + 0.10(17) = 2.70 ns
Translation overhead = 0.30 + 0.02(40) = 1.10 ns
Effective AMAT = 2.70 + 1.10 = 3.80 ns""")
p('Nested expression and L3/L2 service [1]; cache AMAT [1]; translation/effective total [1].<br/><b>(b)</b> No L3: L2 service = 4+0.25(80)=24 ns. Cache AMAT=1+0.10(24)=3.4 ns. Effective=<b>4.5 ns</b> [1].<br/><b>(c)</b> Full L1/L2/L3 configuration meets 4 ns with <b>0.2 ns margin</b>; no-L3 design exceeds it by 0.5 ns [1]. Do not multiply TLB miss probability into cache miss rates: the question defines separate additive penalties.')
p('<b>41(a).</b> Page size=8192=2^13 B. Offset=<b>13 bits</b>; VPN=32-13=<b>19 bits</b>. Entries=2^19=<b>524288</b>. Size=2^19 x 8=2^22 B=<b>4 MiB</b>. [bit split 1, entries/size 1]<br/><b>(b)</b> 0x6123 = 3 x 0x2000 + 0x123, so VPN=3 and offset=0x123. PA=0xA x 0x2000 + 0x123 = <b>0x14123</b> [1]. With 8 KiB pages the split is 13 bits, so retaining only the last three hex digits is not a general translation rule.<br/><b>(c)</b> TLB hit: 10+80=90 ns; miss: 10+2(80)=170 ns. EAT=0.95(90)+0.05(170)=<b>94 ns</b> [1].<br/><b>(d)</b> A TLB miss can be resolved using a present, permitted PTE in RAM. A page fault requires OS handling because a referenced virtual page is absent from RAM (under the stated demand-paging model); it is not implied by the TLB miss [1].')
p('Sanity checks for memory questions','Sub');p('A lower-level local miss rate applies only to traffic reaching that level. Translation and cache time must use the explicitly stated serial/overlap model. Dirty write-back cost must not be invented when the question excludes it. Page offset bits survive translation unchanged; page and cache-line sizes are different quantities.')
new();p('Section C | Multicore, accelerators and security','Sub')
p('<b>42(a).</b> M: one valid owner, dirty relative to memory. E: one valid owner, clean. S: clean and potentially shared. I: no valid local copy. E permits the silent <b>E to M</b> transition on a write. [states/cleanliness 1.5, silent write 0.5]')
table([['Order','Thread A','Thread B','Memory count'],['1','load count -&gt; 0','','0'],['2','','load count -&gt; 0','0'],['3','local value = 0+1','','0'],['4','','local value = 0+1','0'],['5','store 1','','1'],['6','','store 1','1']],[45,180,180,106])
p('<b>(b)</b> The lost-update interleaving [1]. An atomic fetch-add, a correct LL/SC retry loop, or a lock acquired using an atomic primitive makes the critical read-modify-write indivisible [1]. A plain load/store flag without atomic acquisition is insufficient.<br/><b>(c)</b> Coherence provides per-location agreement/order; the memory model governs visibility/order across different locations. A producer must publish data with release ordering, and a consumer must observe the flag with acquire ordering, or use equivalent correct lock/fence synchronisation. MESI alone does not supply that program-level ordering [1].')
p('<b>43(a).</b> S6 = 1/[(1-0.75)+0.75/6] = 1/0.375 = <b>8/3 = 2.667 times</b> [1]. Infinite-core limit=1/0.25=<b>4 times</b> [1].<br/><b>(b)</b> CPU for branch-heavy control: low latency and flexible control flow; GPU for large batches of independent pixels: many parallel threads/lanes; TPU-style array for large dense matrices: repeated multiply-accumulate with local operand reuse [0.5 per justified mapping].<br/><b>(c)</b> A transient instruction can touch a secret-dependent cache line. Squashing its architectural register/memory results need not remove that cache footprint; later timing observations can reveal which line was touched [0.5]. Classic Spectre manipulates prediction to induce victim transient execution, such as a bounds-check bypass [0.5]. Classic Meltdown transiently accesses privileged data before the permission fault prevents architectural completion on vulnerable hardware [0.5].')
save('MCA_EndSem_Answers_and_Marking_Guide.pdf','Answers and marking guide')
print('Built PDFs and plain-text companions in',OUT)
