from pathlib import Path
import sys
sys.path.insert(0,'/Users/mayanksharma/Documents/Codex/2026-11-27/https-my-newtonschool-co-course-sx5b8etfa244/work')
from content import problems as old
items=[]
def add(title,source,q,s):items.append(dict(n=len(items)+1,title=title,source=source,q=q,s=s))
a='Lecture 023: Memory Wall, PDF page '
b='Lecture 025: Replacement / Writes / AMAT, PDF page '
add('DDR clock and CAS conversion',a+'36',
'DDR4-2666 uses a 1333 MHz clock and CL19. DDR4-3200 uses a 1600 MHz clock and CL16. Find each CAS latency in ns and compare. Treat the given clock values as authoritative.',
'Actual clock use karo, transfer rate nahi. tCAS(ns)=CL x1000 / clock(MHz).\nDDR4-2666: 19x1000/1333=14.25356 ns. DDR4-3200: 16x1000/1600=10 ns.\nSecond module has 4.25356 ns lower CAS latency. CAS-only latency ratio=14.25356/10=1.42536. Yeh full RAM-access speedup nahi hai; activation/controller delays alag ho sakte hain.')
add('Different CL values, equal time',a+'34',
'Compare CL16 at an actual DRAM clock of 1600 MHz with CL8 at 800 MHz. Give CAS latency in ns and CPU cycles at 4 GHz.',
'CL16: 16/1.6=10 ns. CL8: 8/0.8=10 ns. Dono equal.\n4 GHz CPU par 1 ns=4 CPU cycles, hence each CAS delay=40 CPU cycles.\nCL counts DRAM clock ticks; CPU cycles aur DRAM cycles ko mix mat karo.')
add('L1 warm-up and hit-rate improvement',a+'30',
'L1 lookup is 4 cycles, hit rate 95%, and extra DRAM penalty 200 cycles. Find AMAT. Repeat for 99% hits. Compare with 200-cycle uncached accesses.',
'm=1-h. Baseline AMAT=4+0.05x200=14 cycles.\nAt 99% hits: AMAT=4+0.01x200=6 cycles. Cache-access speedup from hit-rate improvement=14/6=2.33333.\nAgainst the specified 200-cycle uncached path: speedups are 200/14=14.28571 and 200/6=33.33333. CPU-program speedup tabhi same hoga jab poora runtime isi access cost se governed ho.')
add('Adding L2 to an L1 hierarchy',a+'31; '+b+'23 (repeated example merged)',
'L1: 4 cycles, 95% hits. L2 incremental lookup: 12 cycles, 80% local hits. Extra DRAM service: 200 cycles. Find AMAT with and without L2, the access-time speedup, and global DRAM-refill rate.',
'Without L2: 4+0.05x200=14 cycles.\nL2 service average=12+0.20x200=52 cycles. With L2: 4+0.05x52=6.6 cycles.\nAccess-time speedup=14/6.6=2.121212. Global DRAM-refill rate=0.05x0.20=0.01=1%.\nL2 ka 20% miss rate sirf L1 misses ke upar apply hota hai.')
add('Solve backwards for a hit rate',a+'36',
'L1 lookup takes 2 cycles, hit rate is 90%, and an extra DRAM access costs 150 cycles. Find AMAT and the hit rate required for AMAT=5 cycles.',
'Current AMAT=2+0.10x150=17 cycles.\nFor target: 2+(1-h)x150=5. So 1-h=3/150=0.02; h=0.98=98%.\nFor AMAT at most 5 cycles, hit rate kam-se-kam 98% chahiye.')
add('Sequential line utilisation',a+'36',
'A cold aligned array of eight-byte doubles is scanned sequentially. Lines contain 64 bytes. Assume each line is fully used before eviction and ignore prefetching. Find elements/line, steady miss rate and hit rate.',
'Elements per line=64/8=8. Pehla element miss, next seven hit.\nMiss rate=1/8=12.5%; hit rate=7/8=87.5%.\nExact fraction assumes a whole number of fully consumed lines, or the long-scan limit.')
add('One-level AMAT',b+'20, first example',
'Cache lookup is 1 cycle, miss rate is 5%, and extra miss penalty is 100 cycles. Find AMAT.',
'Har reference lookup pay karta hai. AMAT=1+0.05x100=6 cycles.\nCommon error: 0.95x1+0.05x100=5.95 wrong hoga because 100 is EXTRA penalty, total miss-path time nahi.')
add('Mixed ns and cycles',b+'20, second example',
'A CPU runs at 2 GHz. Cache lookup takes 2 cycles, miss rate is 4%, and extra miss penalty is 60 ns. Find AMAT in both ns and CPU cycles.',
'Clock period=1/2=0.5 ns. Lookup=2x0.5=1 ns.\nAMAT=1+0.04x60=3.4 ns. In cycles: 3.4/0.5=6.8 cycles.\nAlternative: penalty=60/0.5=120 cycles, AMAT=2+0.04x120=6.8 cycles.')
add('Local and global miss-rate funnel',b+'21',
'Of 10,000 CPU references, L1 hits on 9600. L2 receives the remaining references and hits on 300. Find L1 miss rate, L2 local miss rate, L2 global miss rate and references reaching DRAM.',
'L1 misses=10,000-9600=400, so m1=400/10,000=4%.\nL2 misses=400-300=100. Local m2=100/400=25%. Global L2 miss rate=100/10,000=1%=m1xm2.\nDRAM receives 100 demand refills. Global percentage ka denominator original 10,000 hai.')
add('Two-level numerical',b+'22',
'L1 lookup=1 cycle, L1 miss=4%. L2 incremental lookup=10 cycles, local miss=25%. Extra DRAM penalty=150 cycles. Find AMAT.',
'Inside se solve karo. L2 average=10+0.25x150=47.5 cycles.\nAMAT=1+0.04x47.5=2.9 cycles.\nExpanded check: 1+0.04x10+0.04x0.25x150=1+0.4+1.5=2.9.')
add('Three levels, incremental latencies',b+'24',
'L1: lookup 4 cycles, miss 5%. L2: lookup 12 cycles, local miss 20%. L3: lookup 40 cycles, local miss 50%. Extra DRAM penalty 200 cycles. Find AMAT and fraction reaching DRAM.',
'L3 average=40+0.50x200=140 cycles.\nL2 average=12+0.20x140=40 cycles.\nAMAT=4+0.05x40=6 cycles.\nDRAM fraction=0.05x0.20x0.50=0.005=0.5%. Small last-level rate ko directly 50% of all CPU accesses mat samajhna.')
add('Bigger versus faster L1',b+'25',
'Design A: lookup 1 cycle, miss 6%. Design B: lookup 2 cycles, miss 4%. Both have extra miss penalty P cycles. Compare at P=20 and P=100; find break-even P.',
'A=1+0.06P; B=2+0.04P.\nAt P=20: A=2.2, B=2.8 cycles; A wins.\nAt P=100: A=7, B=6 cycles; B wins.\nBreak-even: 1+0.06P=2+0.04P gives P=50 cycles. Below 50 A wins; above 50 B wins.')
add('Inverse single-level target',b+'26, part a',
'Lookup=1 cycle, extra miss penalty=50 cycles. What minimum hit rate keeps AMAT at most 2 cycles?',
'1+50m<=2 gives m<=1/50=0.02.\nHit rate h=1-m>=0.98=98%. Boundary check: 1+0.02x50=2 cycles.')
add('Inverse L2 local miss target',b+'26, part b',
'L1 lookup=1 cycle, L1 miss=5%. L2 lookup=10 cycles. Extra DRAM penalty=200 cycles. Find maximum L2 local miss rate for AMAT at most 2 cycles.',
'1+0.05(10+200m2)<=2.\n10+200m2<=20; m2<=10/200=0.05=5%. Required L2 local hit rate>=95%.\nGlobal DRAM rate at boundary=0.05x0.05=0.25%.')
add('Dirty victims with and without hiding',b+'27',
'Lookup=1 cycle, miss=5%. Every miss fetches a line in 20 extra cycles. Of victims, 40% are dirty and writing one back costs 20 more cycles. Find AMAT without overlap, then with an ideal buffer that completely hides write-back delay.',
'Expected miss penalty without overlap=20+0.40x20=28 cycles.\nAMAT=1+0.05x28=2.4 cycles.\nWith ideal complete write-back hiding: AMAT=1+0.05x20=2 cycles. Delay drops 0.4 cycles/access; eventual write traffic disappear nahi hota.')
add('Which improvement saves most?',b+'28',
'Baseline: L1 lookup 4 cycles, miss 5%; L2 lookup 12 cycles, local miss 20%; DRAM extra 200 cycles. Independently evaluate: (a) L1 hit 97%, (b) L2 local hit 82%, (c) L2 lookup 10 cycles, (d) L1 lookup 3 cycles. Find each AMAT and reduction from baseline.',
'Baseline=4+0.05(12+0.20x200)=6.6 cycles. Changes independent hain.\nChange | AMAT cycles | Reduction cycles\nL1 hit 97% | 4+0.03x52=5.56 | 1.04\nL2 hit 82% | 4+0.05(12+0.18x200)=6.40 | 0.20\nL2 lookup 10 | 4+0.05(10+0.20x200)=6.50 | 0.10\nL1 lookup 3 | 3+0.05x52=5.60 | 1.00\nBest specified improvement: L1 hit rate to 97%, saving 1.04 cycles/access.')
add('Three-level end-of-lecture practice',b+'32, question 3',
'L1 lookup 1 cycle, miss 3%; L2 lookup 8 cycles, local miss 30%; L3 lookup 30 cycles, local miss 40%; extra DRAM penalty 200 cycles. Find AMAT and percentage of CPU accesses reaching DRAM.',
'L3=30+0.40x200=110 cycles. L2=8+0.30x110=41 cycles.\nAMAT=1+0.03x41=2.23 cycles.\nGlobal DRAM fraction=0.03x0.30x0.40=0.0036=0.36%.')
add('Cache stalls become CPI',b+'32, question 4',
'Base CPI=1.2 already includes all hit processing. There are 1.4 references/instruction, L1 miss rate 3%, and extra penalty 80 cycles. Find CPI. Add L2 lookup=12 cycles and local miss=20%, leaving base CPI unchanged. Find new CPI and runtime speedup at the same frequency.',
'Without L2: stall CPI=1.4x0.03x80=3.36; total CPI=4.56.\nWith L2: L1 miss penalty=12+0.20x80=28 cycles. Stall CPI=1.4x0.03x28=1.176; total CPI=2.376.\nSame instruction count and clock: speedup=4.56/2.376=1.919192. L1 hit time dobara charge mat karo.')
for qnum in [14,16,20,23,34,36]:
 p=old[qnum-1]
 add(p['title'],f'Existing Contest 2 practice: question {qnum}',p['q'],p['s'])
add('Mixed-unit three-level hierarchy','New hard problem 1',
'CPU=3.2 GHz. L1 lookup=3 CPU cycles, miss=6%. L2 incremental lookup=5 ns, local miss=25%. L3 lookup=60 CPU cycles, local miss=40%. DRAM adds 75 ns. Find AMAT in ns and cycles, global DRAM rate, and L2/L3/DRAM demand counts for one million CPU references.',
'Clock=1/3.2=0.3125 ns. H1=3x0.3125=0.9375 ns; H3=60x0.3125=18.75 ns.\nL3 average=18.75+0.40x75=48.75 ns. L2=5+0.25x48.75=17.1875 ns.\nAMAT=0.9375+0.06x17.1875=1.96875 ns=6.3 CPU cycles.\nCounts: L2=60,000; L3=15,000; DRAM=6000. Global DRAM rate=0.06x0.25x0.40=0.6%.')
add('Four levels and a microsecond conversion','New hard problem 2',
'CPU=2.5 GHz. L1 lookup=2 cycles, miss=4%. L2 lookup=8 cycles, local miss=30%. L3 lookup=12 ns, local miss=25%. L4 lookup=100 cycles, local miss=20%. Extra DRAM service=0.12 microseconds. Find AMAT in ns and CPU cycles and global DRAM rate.',
'Clock=0.4 ns. H1=0.8 ns, H2=3.2 ns, H4=40 ns. DRAM=0.12x1000=120 ns.\nL4=40+0.20x120=64 ns. L3=12+0.25x64=28 ns.\nL2=3.2+0.30x28=11.6 ns. AMAT=0.8+0.04x11.6=1.264 ns.\nIn CPU cycles: 1.264/0.4=3.16. Global DRAM=0.04x0.30x0.25x0.20=0.0006=0.06%.')
add('Inverse rate plus an impossible target','New hard problem 3',
'CPU=3 GHz. L1 lookup=2 cycles, miss=5%. L2 lookup=12 cycles, local miss=20%. L3 lookup=15 ns, unknown local miss x. DRAM adds 90 ns. Find maximum x for AMAT<=1.25 ns and minimum L3 hit rate. Can any x in [0,1] achieve AMAT<=1 ns?',
'H1=2/3 ns; H2=12/3=4 ns.\nAMAT=2/3+0.05[4+0.20(15+90x)]=61/60+0.9x ns.\nFor 1.25 ns: x<=(1.25-61/60)/0.9=7/27=25.925926%. L3 hit rate>=20/27=74.074074%.\nAt x=0 the minimum AMAT is 61/60=1.0166667 ns. Therefore 1 ns target impossible hai, even with perfect L3 hits.')
add('Convert global miss rates into local rates','New hard problem 4',
'L1 global miss rate=8%; fraction of all CPU references missing L2=2%; fraction missing L3=0.5%. Incremental lookup times are L1=1 ns, L2=5 ns, L3=20 ns; extra DRAM=100 ns. Find local L2/L3 miss rates, AMAT, and demand counts for 200,000 references.',
'm1=0.08. Local m2=0.02/0.08=0.25. Local m3=0.005/0.02=0.25.\nAMAT=1+0.08x5+0.02x20+0.005x100=2.3 ns.\nCounts: L1=200,000; L2=16,000; L3=4000; DRAM=1000.\nExpanded formula mein global rates directly use ho sakte hain; nested formula mein local rates chahiye.')
add('Cumulative latency is not incremental latency','New hard problem 5',
'TOTAL service time measured from the original CPU request is 2 ns for an L1 hit, 8 ns for an L2 hit, 25 ns for an L3 hit, and 120 ns for DRAM. Local miss rates are 10%,20%,25%. Find AMAT using disjoint outcome probabilities, then derive equivalent incremental costs and verify.',
'Outcome probabilities: L1 hit=0.9; L2 hit=0.1x0.8=0.08; L3 hit=0.1x0.2x0.75=0.015; DRAM=0.1x0.2x0.25=0.005. Sum=1.\nAMAT=0.9x2+0.08x8+0.015x25+0.005x120=3.415 ns.\nIncremental costs: H1=2, H2=8-2=6, H3=25-8=17, memory extra=120-25=95 ns.\nNested check: 2+0.1[6+0.2(17+0.25x95)]=3.415 ns.\nUsing total 8,25,120 as incremental values would incorrectly give 3.9 ns.')
add('Frequency increase with fixed memory times','New hard problem 6',
'At 4 GHz: L1 lookup=4 cycles, miss=5%; L2 lookup=12 cycles, local miss=20%; L3 lookup=40 cycles, local miss=40%; DRAM extra=80 ns. Increase frequency to 5 GHz. L1 still takes 4 cycles; L2/L3/DRAM PHYSICAL times stay fixed. Find old/new data AMAT in ns and cycles. A program has 0.4 data references/instruction and base CPI=1.1 including hit processing; find old/new runtime per instruction and speedup. No other stalls.',
'Old physical H1=1 ns, H2=3 ns, H3=10 ns. Lower hierarchy cost=3+0.2(10+0.4x80)=11.4 ns.\nOld AMAT=1+0.05x11.4=1.57 ns=6.28 cycles.\nAt 5 GHz H1=0.8 ns; lower hierarchy unchanged. New AMAT=0.8+0.57=1.37 ns=6.85 cycles.\nMiss stalls per instruction in physical time=0.4x0.05x11.4=0.228 ns in both designs.\nOld time/instruction=1.1/4+0.228=0.503 ns. New=1.1/5+0.228=0.448 ns. Speedup=0.503/0.448=1.122768.\nHigher AMAT in cycles ke bawajood physical access time improve ho sakta hai.')
add('Dirty costs at two different levels','New hard problem 7',
'CPU=2 GHz. L1 lookup=2 cycles, miss=4%; L2 lookup=8 ns, local miss=25%; L3 lookup=20 ns, local miss=40%; DRAM refill=100 ns. Every L1 miss additionally pays an expected write-back cost: 30% of L1 victims cost 8 ns each. Every L3 miss has a 50% dirty victim costing another 100 ns. No overlap. Upper write-backs create no additional lower lookups or evictions beyond these stated charges. Find AMAT and, per million CPU references, L1 dirty write-backs and DRAM read/write bytes for 64-byte lines.',
'H1=2/2=1 ns. L3 miss penalty=100+0.5x100=150 ns. L3 average=20+0.4x150=80 ns.\nL1 miss service=0.3x8+8+0.25x80=30.4 ns. AMAT=1+0.04x30.4=2.216 ns=4.432 cycles.\nL1 dirty write-backs=1,000,000x0.04x0.30=12,000 lines (768,000 bytes to L2).\nDRAM refills=1,000,000x0.04x0.25x0.40=4000. DRAM dirty write-backs=2000.\nDRAM data bytes=(4000+2000)x64=384,000. L1-to-L2 bytes ko DRAM traffic mein directly add mat karo.')
add('Block size, bandwidth and break-even','New hard problem 8',
'Design A uses 64-byte lines, L1 lookup 0.5 ns, L1 miss 6%. B uses 128-byte lines, lookup 0.7 ns, miss 4%. Both have L2 incremental lookup 4 ns/local miss 25%, L3 lookup 15 ns/local miss 40%. DRAM refill adds 50 ns setup plus Bline/b ns transfer, with bandwidth b bytes/ns. Find both AMATs at b=16 and the bandwidth where they tie. Rates are fixed as given; no write-backs.',
'For either line size L, lower hierarchy=4+0.25[15+0.40(50+L/b)]=12.75+0.1L/b ns.\nA AMAT=0.5+0.06(12.75+6.4/b)=1.265+0.384/b.\nB AMAT=0.7+0.04(12.75+12.8/b)=1.21+0.512/b.\nAt b=16: A=1.289 ns; B=1.242 ns.\nTie: 1.265+0.384/b=1.21+0.512/b gives b=0.128/0.055=2.3272727 bytes/ns=2.3272727 GB/s (decimal).\nBelow this positive threshold A wins; above it B wins. Larger line ka refill slow bandwidth par expensive hai.')
add('When is an added L3 worthwhile?','New hard problem 9',
'L1 lookup 1 ns/miss 5%; L2 lookup 5 ns/local miss 30%; extra DRAM 100 ns. Add L3 with lookup 12 ns/local miss 40%. Find old/new AMAT and access-time speedup. With the L3 miss rate fixed at 40%, find the largest L3 lookup time that ties the old design. With lookup fixed at 12 ns, find maximum local miss rate for new AMAT<=2 ns.',
'Old AMAT=1+0.05(5+0.30x100)=2.75 ns.\nNew=1+0.05[5+0.30(12+0.40x100)]=2.03 ns. Speedup=2.75/2.03=1.354680.\nFor L3 to tie: H3+0.4x100=100, so H3=60 ns. Strict benefit requires H3<60 ns.\nFor target 2 ns with H3=12: AMAT=1.43+1.5m3<=2, hence m3<=0.38=38%; hit rate>=62%. The stated 40% miss design improves AMAT but narrowly misses the 2 ns target.')
add('Infer frequency and two unknown local rates','New hard problem 10',
'L1 lookup is 2 CPU cycles and is measured as 0.8 ns. L2 lookup is 10 cycles; DRAM adds 100 ns. Global DRAM-refill rate is 1% of CPU references. Measured AMAT is 2.12 ns. Find CPU frequency, local L1 and L2 miss rates, and AMAT in cycles.',
'Clock period=0.8/2=0.4 ns, so frequency=2.5 GHz. L2 lookup=10x0.4=4 ns.\nLet m1,m2 be local rates. Given m1m2=0.01.\nAMAT=0.8+4m1+100m1m2=1.8+4m1=2.12, so m1=0.08=8%.\nm2=0.01/0.08=0.125=12.5%.\nAMAT in cycles=2.12/0.4=5.3. Plug-back: 0.8+0.08(4+0.125x100)=2.12 ns.')
add('DDR marketing rates inside an AMAT problem','New hard problem 11',
'Memory A: DDR4-3200 CL16 (actual clock 1600 MHz). Memory B: DDR5-6000 CL36 (actual clock 3000 MHz). Extra DRAM penalty is 50 ns plus CAS time; ignore bandwidth differences. A 4 GHz CPU has L1 lookup 4 cycles/miss 5% and L2 lookup 12 cycles/local miss 20%. Find CAS time, penalty and AMAT with each memory in ns/cycles. Keeping B, what maximum L1 miss rate matches A\'s original AMAT?',
'CAS A=16/1.6=10 ns; CAS B=36/3=12 ns. Extra penalties are 60 and 62 ns. Faster transfer-rate label does not guarantee lower CAS time.\nCPU period=0.25 ns: H1=1 ns; H2=3 ns.\nAMAT A=1+0.05(3+0.2x60)=1.75 ns=7 cycles.\nAMAT B=1+0.05(3+0.2x62)=1.77 ns=7.08 cycles.\nFor B to match: 1+m1(15.4)<=1.75 gives m1<=0.75/15.4=4.87012987%.\nNo bandwidth conclusion nikalo: question ne bandwidth differences explicitly exclude kiye hain.')
add('Shared lower hierarchy with separate I/D rates','New hard problem 12',
'CPU=3 GHz. Data L1 lookup=3 cycles, miss=3%; instruction L1 miss=0.5%. Both use L2 incremental lookup 9 cycles/local miss 25%, then L3 lookup 30 cycles/local miss 40%, then extra DRAM 0.08 microseconds. A program has 0.4 data references/instruction and base CPI=1.2 including all cache-hit processing. Find data AMAT, total CPI, and runtime for 10^8 instructions. Finally find maximum L2 local miss rate for CPI<=1.6; other values stay fixed. No overlap or other stalls.',
'Physical times: H1=1 ns, H2=3 ns, H3=10 ns, DRAM=80 ns.\nL1 miss service=3+0.25(10+0.4x80)=13.5 ns=40.5 CPU cycles.\nData AMAT=1+0.03x13.5=1.405 ns=4.215 cycles.\nDemand L1 misses/instruction=0.005+0.4x0.03=0.017. Stall CPI=0.017x40.5=0.6885. Total CPI=1.8885.\nRuntime=10^8x1.8885/(3x10^9)=0.06295 s=62.95 ms.\nFor variable L2 local miss y, L1 penalty=3+y(42) ns=9+126y cycles.\nCPI=1.2+0.017(9+126y)=1.353+2.142y. Target gives y<=(1.6-1.353)/2.142=0.11531279=11.531279%. Required L2 hit rate>=88.468721%.')
assert len(items)==36
