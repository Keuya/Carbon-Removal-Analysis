# Carbon Removal Pathways — An Investor's Screen

**Question:** which carbon-removal pathways are worth buying or building at each
price point, once you adjust for permanence, MRV credibility and realistic scale —
and which fit emerging-market energy and land constraints?

This is deliberately not a climate explainer. The gap between emissions and
removals is well documented; the open commercial question is *where the money
should go*. All inputs are **ranges**, because in this market the spread is the
analysis.

## The screen

| Pathway | Cost (USD/t) | Permanence | MRV (1–5) | 2050 potential | EM fit |
|---|---|---|---|---|---|
| Afforestation / reforestation | 5–50 | ~decades, reversible | 2 | ~2.5 Gt/yr | land vs food conflict, fire/drought reversal |
| Soil carbon | 10–60 | ~decades | 1 | ~1.5 Gt/yr | co-benefits, but weakest measurement in class |
| Biochar | 90–250 | centuries | 3 | ~1 Gt/yr | **strong** — crop residues, distributed kilns |
| Enhanced rock weathering | 80–300 | 10,000+ yrs | 3 | ~1.5 Gt/yr | **strong** — basalt + warm wet farmland |
| BECCS | 100–300 | geological | 4 | ~1.5 Gt/yr | needs biomass industry + CO₂ storage |
| DAC + storage | 400–1,000 | geological | 5 | ~1 Gt/yr | energy-siting play — clean-grid EMs win |

![Cost ranges vs buyers](outputs/cost_ranges_vs_buyers.png)
![Quality frontier](outputs/quality_frontier.png)

## Investment implications

1. **The market has split in two.** Legacy voluntary credits clear at $5–20/t;
   durable-CDR buyers (Frontier-type portfolios) pay $100–600/t. Nothing durable
   fits inside the legacy price, so "cheap vs quality" is now the whole game —
   own the pathway that matches your buyer, not the cheapest tonne.
2. **Biochar and enhanced weathering are the emerging-market sweet spot.** They
   sit inside the durable buyers' price band today, use inputs Africa has in
   surplus (crop residue, basalt, warm wet farmland), and create farm-level
   co-benefits that de-risk community acceptance. This is where an East-African
   developer has a genuine cost edge over OECD projects.
3. **DAC is an energy-infrastructure bet, not a chemistry bet.** Its cost floor is
   set by clean power and heat prices — see the companion repo
   [Direct-Air-Capture-Energy-Consumption](https://github.com/Keuya/Direct-Air-Capture-Energy-Consumption)
   for why Kenya's geothermal Rift Valley is one of the best DAC sites anywhere.
4. **MRV and permanence are bankability, not paperwork.** Buyers discount or
   refuse tonnes they cannot verify; soil carbon's MRV problem is why its price
   stays low despite huge potential. For project developers, MRV cost per tonne
   behaves exactly like O&M in a power project — it belongs in the model.

## Update, December 2026

Knowledge refresh. The screen is unchanged; the full note with sources and caveats is in [docs/knowledge_update_2026-12.md](docs/knowledge_update_2026-12.md).

- The CDR.fyi and OPIS 2026 survey puts the average gap between what durable buyers expect to pay and suppliers expect to receive at US$98 per tonne, narrowing to a projected US$48 by 2030. Neither side expects durable removal near US$100 per tonne by 2030.
- Reported prices per pathway differ across secondary sources. Enhanced weathering is reported near US$300 to 352 per tonne, at or above the top of the range in this screen.
- Frontier reportedly added US$915 million in 2026, taking its total to US$1.8 billion. Kenya's National Circular Economy Strategy now recognises carbon removal.

## What would change these conclusions

- A credible compliance price above ~$100/t (e.g. CORSIA tightening, EU CRCF)
  would pull biochar/ERW volumes forward violently.
- MRV breakthroughs in soil carbon would re-rate the largest-potential pathway.
- DAC cost declines below ~$300/t would start crowding durable budgets.

## Run it

```bash
pip install -r requirements.txt
python cdr_pathway_screen.py
```

Outputs (`outputs/`): the screen as CSV, cost-range chart with buyer bands, and
the permanence-vs-cost quality frontier.

`carbon removal analysis.ipynb` — original exploratory notebook (NOAA CO₂ data
pull and emissions-gap framing), kept for reference.

## Sources

IPCC AR6 WG3 ch.12, NASEM *Negative Emissions Technologies*, Frontier/Stripe
published purchase agreements, *State of CDR* report, Climeworks and Charm
public pricing. Ranges are current deal ranges, not theoretical potentials.
