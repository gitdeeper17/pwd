import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle
import numpy as np
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.edgecolor":"#2B2B3A","axes.linewidth":1.1,"mathtext.fontset":"dejavusans"})
INK="#4A2C6D"; GRN="#2E7D5B"; ORG="#D9822B"; RED="#B3261E"; BLU="#2F6DB5"; PUR="#6B4FA0"; GRY="#5B6070"; GRID="#D6D9E0"; TEAL="#1F7F86"
LG="#E3F2EA"; LO="#FCEBCB"; LR="#F7D9D6"; LB="#DCE7F7"; LP="#E9E2F4"; LN="#F3EEF8"
def save(fig,n): fig.savefig(f"figures/{n}.png",dpi=300,bbox_inches="tight",pad_inches=0.15,facecolor="white"); plt.close(fig)
def canvas(w,h,xl,yl):
    fig,ax=plt.subplots(figsize=(w,h),facecolor="white"); ax.set_xlim(0,xl); ax.set_ylim(0,yl); ax.axis("off"); return fig,ax
def box(ax,x,y,w,h,txt="",ec=INK,fc="white",fs=10,bold=False,lw=1.8):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.12",fc=fc,ec=ec,lw=lw))
    if txt: ax.text(x+w/2,y+h/2,txt,ha="center",va="center",fontsize=fs,fontweight="bold" if bold else "normal",linespacing=1.35)
def arr(ax,p,q,c="#444",lw=1.8): ax.add_patch(FancyArrowPatch(p,q,arrowstyle="-|>",mutation_scale=15,color=c,lw=lw,shrinkA=0,shrinkB=0))
def title(ax,x,y,t,fs=13.5): ax.text(x,y,t,ha="center",fontsize=fs,color=INK,fontweight="bold")

# F1 scope
fig,ax=canvas(12,5.4,12,5.4); title(ax,6,5.1,"Scope of the original theorem and of the present test")
box(ax,0.3,1.2,5.2,3.3,"",BLU,LB,lw=2.2); ax.text(2.9,4.1,"Original result (as stated in the draft)",ha="center",fontweight="bold",color=BLU,fontsize=10.5)
ax.text(2.9,2.85,"single-particle Dirac walk\none mass operator per step\nstep is palindromic  <=>  Dirac structure\n(3D: if and only if)",ha="center",va="center",fontsize=10,linespacing=1.6)
box(ax,6.5,1.2,5.2,3.3,"",RED,LR,lw=2.2); ax.text(9.1,4.1,"Question tested here",ha="center",fontweight="bold",color=RED,fontsize=10.5)
ax.text(9.1,2.85,"two-electron helium walk\ngenuine two-body term V_ee\nis the palindrome still necessary\nand sufficient?",ha="center",va="center",fontsize=10,linespacing=1.6)
arr(ax,(5.5,2.85),(6.5,2.85),GRY,2.4); ax.text(6.0,3.15,"add V_ee",ha="center",fontsize=9.5,color=GRY)
ax.text(6,0.55,"Neither outcome refutes the original theorem within its own scope.",ha="center",fontsize=10.5,style="italic",color=INK)
save(fig,"Figure_01_Scope")

# F2 Hamiltonian terms
fig,ax=canvas(12.4,5.2,12.4,5.2); title(ax,6.2,4.9,"Terms of the helium Hamiltonian and their role in the test")
T=[("Kinetic","free Dirac walk\nX Y Z shifts and coins","covered by the original\npalindromic theorem",BLU,LB),("Nuclear attraction","one-body phase V_nuc\napplied to each electron","external potential;\nno electron-electron coupling",GRN,LG),("Electron-electron repulsion","two-body phase V_ee\nfunction of |r1 - r2|","the only term outside the\noriginal theorem's scope",RED,LR)]
for i,(h,a,b,c,f) in enumerate(T):
    x=0.3+i*4.1; box(ax,x,0.7,3.8,3.6,"",c,f,lw=2.2); ax.text(x+1.9,3.85,h,ha="center",fontweight="bold",color=c,fontsize=11); ax.text(x+1.9,2.8,a,ha="center",va="center",fontsize=9.8,linespacing=1.5); ax.plot([x+0.3,x+3.5],[2.05,2.05],c=c,lw=1); ax.text(x+1.9,1.3,b,ha="center",va="center",fontsize=9.8,linespacing=1.5,style="italic")
save(fig,"Figure_02_HamiltonianRoles")

# F3 orderings
O={"P1":"XYZTZYX","P2":"ZYXTXYZ","P3":"XZYTYZX","N1":"YZXTXYZ","N2":"ZYXTZYX","N3":"TXYZZYX"}
colr={"X":BLU,"Y":TEAL,"Z":GRN,"T":ORG}
fig,ax=canvas(10.5,6.6,10.5,6.6); title(ax,5.25,6.3,"The six orderings (T denotes the mass rotation)")
for i,(k,s) in enumerate(O.items()):
    y=5.1-i*0.95; ax.text(0.7,y+0.35,k,ha="center",va="center",fontweight="bold",fontsize=11,color=INK)
    for j,ch in enumerate(s): box(ax,1.5+j*1.0,y,0.85,0.7,ch if ch!="T" else "Θ",colr[ch],colr[ch],12,True,1.2); ax.texts[-1].set_color("white")
    pal=(s==s[::-1]); ax.text(9.0,y+0.35,"palindrome" if pal else "not palindromic",ha="left",va="center",fontsize=9.5,color=GRN if pal else RED,fontweight="bold")
ax.plot([5.0,5.0],[0.35,5.95],c=GRY,ls="--",lw=1.4); ax.text(5.0,0.12,"mirror axis (position 4)",ha="center",fontsize=9.5,color=GRY)
ax.set_xlim(0,11.4)
save(fig,"Figure_03_Orderings")

# F4 outcome tree
fig,ax=canvas(12.2,6.2,12.2,6.2); title(ax,6.1,5.9,"Frozen outcomes A to D")
box(ax,3.6,4.6,5.0,0.9,"All convergence checks pass for each ordering",INK,LN,10,True)
box(ax,0.3,2.6,5.4,1.2,"F-nec tested:\nany non-palindromic ordering passes S1 and S2 within 3%?",PUR,LP,9.6)
box(ax,6.5,2.6,5.4,1.2,"F-suf tested:\nany palindromic ordering fails S1/S2 or exceeds 3%\n(no numerical artefact)?",PUR,LP,9.6)
arr(ax,(5.0,4.6),(3.0,3.8),GRY); arr(ax,(7.2,4.6),(9.2,3.8),GRY)
for i,(t,c,f) in enumerate([("A\nnecessity falsified\nonly",ORG,LO),("B\nsufficiency falsified\nonly",ORG,LO),("C\nboth falsified",RED,LR),("D\nH1 survives\n(not proved)",GRN,LG)]):
    box(ax,0.3+i*2.95,0.4,2.7,1.5,t,c,f,9.6,True)
ax.text(6.1,2.2,"yes / no on each test selects exactly one of four outcomes",ha="center",fontsize=9.5,style="italic",color=GRY)
save(fig,"Figure_04_Outcomes")

# F5 dispersion schematic
k=np.linspace(-3,3,400); fig,ax=plt.subplots(figsize=(8.8,5),facecolor="white")
for m,c,l in [(1.0,BLU,"massive (gapped)"),(0.0,RED,"massless (gapless)")]:
    E=np.sqrt(m*m+k*k); ax.plot(k,E,c=c,lw=2.4,label=l); ax.plot(k,-E,c=c,lw=2.4)
ax.annotate("",xy=(0,1),xytext=(0,-1),arrowprops=dict(arrowstyle="<->",color="k",lw=1.6)); ax.text(0.15,0.0,"gap 2m",fontsize=10)
ax.axhline(0,c=GRY,lw=0.8); ax.set_xlabel("momentum k (schematic units)"); ax.set_ylabel("energy E(k)"); ax.legend(loc="upper center"); ax.grid(color=GRID)
ax.set_title("S1 criterion: Dirac dispersion E = ± sqrt(m² + k²), continuum schematic",color=INK,fontweight="bold",fontsize=11.5)
save(fig,"Figure_05_DispersionSchematic")

# F6 box confinement derived
r=np.linspace(0,5.5,300); fig,ax=plt.subplots(figsize=(8.8,5.2),facecolor="white"); ax.set_yscale("log")
ax.plot(r,np.exp(-4*r),c=BLU,lw=2.4,label="trial orbital Z = 2: exp(-4 r)")
ax.plot(r,np.exp(-2*np.sqrt(2*0.9037)*r),c=RED,lw=2.4,label="He asymptotic envelope: exp(-2 sqrt(2I) r), I = 0.9037 a.u.")
ax.axhline(1e-6,c=GRY,ls="--",lw=1.6); ax.text(5.45,1.5e-6,"frozen criterion 1e-6",ha="right",fontsize=9.5,color=GRY)
ax.axvline(2.0,c=ORG,lw=2.2); ax.text(2.05,3e-10,"half-extent of the frozen box\nN a / 2 = 2.0 a.u.",fontsize=9.5,color="#9A5A10")
ax.set_ylim(1e-12,2); ax.set_xlim(0,5.5); ax.set_xlabel("distance from the nucleus r (a.u.)"); ax.set_ylabel("density relative to its peak (prefactor-free)"); ax.legend(loc="upper right",fontsize=9); ax.grid(color=GRID,which="major")
ax.set_title("Derived consistency check of the box-confinement criterion",color=INK,fontweight="bold")
save(fig,"Figure_06_BoxCheck")

# F7 protocol flow
fig,ax=canvas(12.8,5.4,12.8,5.4); title(ax,6.4,5.1,"Frozen numerical protocol (Section 5)")
S=[("1 Lattice","N = 16, a = 0.25 a.u.\n28 qubits\nopen boundaries",BLU,LB),("2 Orderings","P1 P2 P3\nN1 N2 N3\nsame gates",PUR,LP),("3 Projection","dt = 0.05, T = 2000\nsinglet sector\nfixed initial state",GRN,LG),("4 Convergence","dt < 0.5%, T < 1e-4 a.u.\ninitial state < 0.5%\ngrid < 1%, box < 1e-6",ORG,LO),("5 Signature","S1 mass gap\nS2 bound state\nboth within 3%",TEAL,LB),("6 Verdict","F-nec, F-suf\nF-none\nA, B, C or D",RED,LR)]
for i,(h,t,c,f) in enumerate(S):
    x=0.15+i*2.13; box(ax,x,1.5,1.95,2.8,"",c,f,lw=2); ax.text(x+0.97,3.9,h,ha="center",fontweight="bold",color=c,fontsize=10); ax.text(x+0.97,2.65,t,ha="center",va="center",fontsize=7.8,linespacing=1.5)
    if i<5: arr(ax,(x+1.95,2.9),(x+2.13,2.9),GRY)
ax.text(6.4,0.8,"An ordering failing any convergence check is inconclusive, not falsified.",ha="center",fontsize=10,style="italic",color=INK)
save(fig,"Figure_07_ProtocolFlow")

# F8 combinatorics
fig,ax=plt.subplots(figsize=(9,3.8),facecolor="white"); ax.axis("off")
ax.text(0.5,0.93,"Arrangements of the multiset {X,X,Y,Y,Z,Z,Θ} in seven positions: 630",ha="center",fontsize=12,color=INK,fontweight="bold",transform=ax.transAxes)
ax.add_patch(Rectangle((0.03,0.5),0.94*6/630*20,0.22,fc=GRN,ec="k",transform=ax.transAxes))
ax.add_patch(Rectangle((0.03+0.94*6/630*20,0.5),0.94-0.94*6/630*20,0.22,fc=LR,ec="k",transform=ax.transAxes))
ax.text(0.03,0.42,"6 palindromes (bar widened 20x for visibility)\nP1, P2, P3 tested: 3 of 6",fontsize=10,color=GRN,va="top",transform=ax.transAxes)
ax.text(0.97,0.42,"624 non-palindromic arrangements\nN1, N2, N3 tested: 3 of 624",fontsize=10,color=RED,va="top",ha="right",transform=ax.transAxes)
ax.text(0.5,0.08,"630 = 7!/(2!·2!·2!); palindromes require Θ at the centre and a permutation of X, Y, Z: 3! = 6 (derived)",ha="center",fontsize=9.5,style="italic",transform=ax.transAxes)
save(fig,"Figure_08_Combinatorics")

# F9 lattice slice
fig,ax=plt.subplots(figsize=(6.6,6.6),facecolor="white"); ax.set_aspect("equal")
a=0.25; N=16; xs=(np.arange(N)-(N-1)/2)*a
X,Y=np.meshgrid(xs,xs); ax.plot(X,Y,".",c=GRY,ms=4)
ax.add_patch(Rectangle((-2,-2),4,4,fc="none",ec=INK,lw=2)); ax.add_patch(Circle((0,0),0.6,fc=LR,ec=RED,lw=2,alpha=0.8)); ax.plot(0,0,"*",c=RED,ms=14)
ax.text(0.0,-1.0,"characteristic radius ~0.6 a.u.",ha="center",fontsize=9.5,color=RED)
ax.annotate("",xy=(-2,2.25),xytext=(2,2.25),arrowprops=dict(arrowstyle="<->")); ax.text(0,2.35,"N a = 4.0 a.u.",ha="center",fontsize=10)
ax.set_xlim(-2.4,2.4); ax.set_ylim(-2.4,2.7); ax.axis("off"); ax.set_title("Lattice slice (z = 0): 16 x 16 points of spacing 0.25 a.u.",color=INK,fontweight="bold",fontsize=11)
save(fig,"Figure_09_LatticeSlice")
