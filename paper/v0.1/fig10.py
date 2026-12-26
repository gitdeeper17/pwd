
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
exec(open("figs.py").read().split("# F1 scope")[0])
Ns=np.array([8,12,16,20,24,28,32,42,48,64]); amp=16*Ns.astype(float)**6; mem=amp*16/1e9
fig,ax=plt.subplots(figsize=(8.6,5),facecolor="white"); ax.set_yscale("log"); ax.grid(color=GRID)
ax.plot(Ns,mem,"o-",c=INK,lw=2.2,ms=6)
for n,m in zip(Ns,mem):
    if n in (16,20,32,42,64): ax.annotate(f"N={n}\n{m:,.1f} GB",(n,m),textcoords="offset points",xytext=(-8,10),fontsize=8.8,ha="right" if n>20 else "center")
ax.axhline(32,c=ORG,ls="--",lw=1.8); ax.text(9,38,"32 GB workstation (protocol, Section 5.8)",fontsize=9.5,color="#9A5A10")
ax.set_xlabel("lattice points per dimension N"); ax.set_ylabel("state-vector memory, double precision (GB)")
ax.set_title("Derived memory of the two-electron state, 16 N^6 complex amplitudes",color=INK,fontweight="bold",fontsize=11.5)
save(fig,"Figure_10_Memory")
print(dict(zip(Ns.tolist(),np.round(mem,2).tolist())))
