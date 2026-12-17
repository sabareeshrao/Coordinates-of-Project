"""Matplotlib charts with explicit observed cohorts and unavailable live costs."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

COLORS={"normal":"#2563eb","forced":"#ea580c"}


def write_charts(result,out):
    out=Path(out)
    offline=result["provenance"]=="scripted_not_measured"
    label="OFFLINE SCRIPTED REGRESSION — not measured model quality" if offline else "Provider-reported evaluation — human calibration pending"
    with plt.rc_context({"font.family":"DejaVu Sans","font.size":10,"axes.spines.top":False,
                         "axes.spines.right":False,"figure.facecolor":"white","axes.grid":True,
                         "grid.alpha":.18,"axes.axisbelow":True}):
        fig,axes=plt.subplots(2,1,figsize=(10,8),layout="constrained")
        for arm in ("forced","normal"):
            a=result["arms"][arm]
            for kind,style,marker in (("critic","-","o"),("judge","--","s")):
                vals=[d["mean"] for d in a[kind]["rounds"]]
                axes[0].plot(range(4),vals,marker=marker,linestyle=style,color=COLORS[arm],
                             label=f"{arm.title()} · {kind}",linewidth=3.5 if arm=="forced" else 1.4,
                             markersize=8 if arm=="forced" else 4)
            counts=[d["n"] for d in a["judge"]["rounds"]]
            axes[0].text(.01,.04 if arm=="normal" else .10,
               f"{arm.title()} judge observed n: {', '.join(map(str,counts))}",transform=axes[0].transAxes,color=COLORS[arm])
        axes[0].axhline(8,color="#64748b",linestyle=":",label="Acceptance threshold 8")
        axes[0].set(title="Observed scores by draft round",ylabel="Mean score / 10",ylim=(4 if offline else 1,10),xticks=range(4))
        axes[0].legend(loc="upper right",ncol=2,fontsize=9)
        if offline: axes[0].text(.02,.16,"Normal and forced overlap at rounds 0–1.", transform=axes[0].transAxes,fontsize=9,color="#475569")
        for arm in ("forced","normal"):
            data=result["arms"][arm]["round_resources"]
            key="mean_scripted_writer_tokens" if offline else "mean_configured_live_writer_cost_microusd"
            values=[d[key] if offline or d[key] is None else d[key]/1e6 for d in data]
            axes[1].plot(range(4),values,color=COLORS[arm],marker="o",linewidth=3.5 if arm=="forced" else 1.4,
                         markersize=8 if arm=="forced" else 4,label=arm.title())
        axes[1].set(title="Cumulative writer resources at reached rounds",xticks=range(4),xlabel="Draft round (0 = initial)",
            ylabel="Mean scripted model tokens" if offline else "Configured cost estimate (USD)")
        axes[1].legend()
        axes[1].text(.02,.95,"Live API cost: Pending (no provider calls)" if offline else "Price-basis estimate, not an invoice",
            transform=axes[1].transAxes,va="top",fontsize=10,color="#475569",
            bbox={"facecolor":"white","edgecolor":"none","alpha":.9})
        fig.suptitle(label,fontsize=13,fontweight="bold")
        fig.savefig(out/"batch06-score-cost.png",dpi=140,metadata={"Software":"Day06 experiment"})
        plt.close(fig)
        m=result["memory_ablation"];rows=m["rows"];x=range(len(rows))
        fig,axes=plt.subplots(2,1,figsize=(10,7),layout="constrained",height_ratios=[1.2,1])
        for i,row in enumerate(rows):
            a,b=row["judge"]["off"],row["judge"]["on"]
            if a is not None and b is not None:axes[0].plot([i-.14,i+.14],[a,b],color="#94a3b8",linewidth=1)
        axes[0].scatter([i-.14 for i in x],[r["judge"]["off"] for r in rows],label="Memory OFF",s=45,color="#2563eb")
        axes[0].scatter([i+.14 for i in x],[r["judge"]["on"] for r in rows],label="Memory ON",s=45,color="#059669")
        axes[0].set(title="Paired first-draft independent scores",ylabel="Mean rubric score / 10",
                    ylim=(1,10),xticks=list(x),xticklabels=[r["task_id"] for r in rows])
        axes[0].legend(loc="upper right")
        delta=[r["judge"]["delta"] for r in rows]
        axes[1].axhline(0,color="#64748b",linewidth=1)
        axes[1].scatter([i for i,d in enumerate(delta) if d is not None],
                        [d for d in delta if d is not None],color="#7c3aed",s=45,zorder=3)
        axes[1].set(title="Paired lift: ON − OFF (zero is a result)",ylabel="Score difference",xlabel="Held-out task",
                    xticks=list(x),xticklabels=[r["task_id"] for r in rows])
        if all(d==0 for d in delta):axes[1].set_ylim(-.5,.5)
        interval=m["judge"]["interval"];lift=m["judge"]["lift"]["mean"]
        annotation=f"Mean lift {lift:+.2f}; 95% descriptive bootstrap [{interval['lower_95']:+.2f}, {interval['upper_95']:+.2f}]" if interval else "Interval unavailable"
        axes[1].text(.02,.95,annotation,transform=axes[1].transAxes,va="top",fontsize=10)
        fig.suptitle(label,fontsize=13,fontweight="bold")
        fig.savefig(out/"batch06-memory-ablation.png",dpi=140,metadata={"Software":"Day06 experiment"})
        plt.close(fig)
