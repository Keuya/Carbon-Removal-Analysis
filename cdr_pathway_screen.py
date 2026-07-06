"""Carbon removal pathway screen — an investor's comparison, not a climate explainer.

Question: which carbon-removal pathways are worth buying or building at each
price point, once you adjust for permanence, MRV credibility and realistic
scale — and which fit emerging-market energy and land constraints?

All inputs are RANGES from public sources (IPCC AR6 WG3, NASEM, Frontier/
Stripe purchase data, State of CDR report). Point estimates are the enemy in
this market: the spread IS the analysis.

Usage: python cdr_pathway_screen.py   (writes charts + CSV to outputs/)
"""

import os
from dataclasses import dataclass

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT = "outputs"


@dataclass(frozen=True)
class Pathway:
    name: str
    cost_low: float        # USD/t, current deals
    cost_high: float
    permanence_yrs: float  # typical storage duration (order of magnitude)
    mrv_score: int         # 1 (weak/contested) .. 5 (measurable at the meter)
    potential_gt_2050: float   # realistic annual potential mid-estimate
    em_fit: str            # emerging-market fit note


PATHWAYS = [
    Pathway("Afforestation / reforestation", 5, 50, 40, 2, 2.5,
            "land conflicts with food; reversal risk in fire/drought zones"),
    Pathway("Soil carbon", 10, 60, 25, 1, 1.5,
            "smallholder co-benefits but measurement is the weakest in class"),
    Pathway("Biochar", 90, 250, 500, 3, 1.0,
            "strong EM fit: crop residues, distributed kilns, agronomic upside"),
    Pathway("Enhanced rock weathering", 80, 300, 10_000, 3, 1.5,
            "strong EM fit: basalt + warm wet farmland (E. Africa, W. Africa)"),
    Pathway("BECCS", 100, 300, 10_000, 4, 1.5,
            "needs existing biomass industry + CO2 storage; rare in EM today"),
    Pathway("DAC + storage", 400, 1000, 10_000, 5, 1.0,
            "energy-siting play: clean-grid EMs (Kenya geothermal) are prime sites"),
]

BUYER_LINES = {
    "Legacy voluntary market clears ~$5-20/t": 20,
    "Durable-CDR buyers (Frontier-type) pay ~$100-600/t": 350,
}


def main() -> None:
    os.makedirs(OUT, exist_ok=True)

    df = pd.DataFrame([vars(p) for p in PATHWAYS])
    df["cost_mid"] = (df.cost_low + df.cost_high) / 2
    df.to_csv(os.path.join(OUT, "pathway_screen.csv"), index=False)
    print(df[["name", "cost_low", "cost_high", "permanence_yrs", "mrv_score",
              "potential_gt_2050"]].to_string(index=False))

    # Chart 1: cost ranges with buyer willingness-to-pay bands
    fig, ax = plt.subplots(figsize=(10, 5.5))
    for i, p in enumerate(PATHWAYS):
        ax.plot([p.cost_low, p.cost_high], [i, i], lw=8, color="#2b6cb0",
                alpha=0.75, solid_capstyle="round")
        ax.text(p.cost_high + 15, i, f"${p.cost_low:.0f}-{p.cost_high:.0f}",
                va="center", fontsize=8)
    ax.axvspan(5, 20, color="#38a169", alpha=0.15)
    ax.text(12, len(PATHWAYS) - 0.4, "legacy VCM\nprice", fontsize=7,
            color="#38a169", ha="center")
    ax.axvspan(100, 600, color="#c05621", alpha=0.10)
    ax.text(350, len(PATHWAYS) - 0.4, "durable-CDR buyers (Frontier-type)",
            fontsize=7, color="#c05621", ha="center")
    ax.set_yticks(range(len(PATHWAYS)))
    ax.set_yticklabels([p.name for p in PATHWAYS])
    ax.set_xlabel("Cost per tonne CO2 (USD, current deal ranges)")
    ax.set_title("Carbon removal cost ranges vs what buyers actually pay")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "cost_ranges_vs_buyers.png"), dpi=150)

    # Chart 2: the quality frontier - permanence vs cost, bubble = 2050 potential
    fig, ax = plt.subplots(figsize=(9.5, 5.5))
    ax.scatter(df.cost_mid, df.permanence_yrs, s=df.potential_gt_2050 * 300,
               c=df.mrv_score, cmap="viridis", vmin=1, vmax=5, alpha=0.85,
               edgecolors="black", linewidths=0.6)
    for _, r in df.iterrows():
        ax.annotate(r["name"], (r.cost_mid, r.permanence_yrs),
                    xytext=(8, 6), textcoords="offset points", fontsize=8)
    ax.set_yscale("log")
    ax.set_xlabel("Mid cost (USD/t)")
    ax.set_ylabel("Storage permanence (years, log scale)")
    ax.set_title("The quality frontier: permanence vs cost\n"
                 "(bubble = realistic 2050 potential, colour = MRV credibility 1-5)")
    cb = fig.colorbar(ax.collections[0], ax=ax, shrink=0.8)
    cb.set_label("MRV credibility")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "quality_frontier.png"), dpi=150)


if __name__ == "__main__":
    main()
