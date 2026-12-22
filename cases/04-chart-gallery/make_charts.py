"""Draw 15 illustrative charts that follow the chart-selection and data-visualization rules.
Every number is invented. Run: python make_charts.py OUTDIR
"""
import sys, os, textwrap, datetime as dt
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HI, GREY, DARK, LIGHT = "#D95F02", "#BDBDBD", "#333333", "#E6E6E6"
BLUE = "#1F77B4"
CAT = ["#440154", "#31688E", "#21918C", "#7AD151"]
plt.rcParams.update({"font.size": 10, "axes.edgecolor": "#888888", "axes.labelcolor": DARK,
                     "xtick.color": DARK, "ytick.color": DARK, "font.family": "DejaVu Sans"})


def frame(name, title, subtitle, size=(8, 4.8), left=0.2, bottom=0.13, top=0.78, right=0.95):
    fig, ax = plt.subplots(figsize=size)
    fig.subplots_adjust(left=left, right=right, top=top, bottom=bottom)
    fig.text(0.02, 0.965, "\n".join(textwrap.wrap(title, 68)), fontsize=12.5, fontweight="bold",
             va="top", ha="left", color=DARK)
    fig.text(0.02, top + 0.035, subtitle, fontsize=9, va="bottom", ha="left", color="#666666")
    fig.text(0.02, 0.012, "Illustrative data, invented for this demonstration. Not a real company.",
             fontsize=7.5, color="#888888", va="bottom")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
    return fig, ax


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=130, facecolor="white")
    plt.close(fig)


# 01 standard bar --------------------------------------------------------------------------
units = {"Retail": 412, "Industrial": 358, "Services": 301, "Digital": 247, "Logistics": 219,
         "Energy": 188, "Health": 142, "Food": 120, "Other": 64}
items = sorted(units.items(), key=lambda kv: kv[1])
lead = (items[-1][1] / items[-2][1] - 1) * 100
fig, ax = frame("01", f"Retail is the largest unit at {items[-1][1]} M EUR, {lead:.0f}% ahead of Industrial",
                "Revenue by business unit, 2025, M EUR")
ax.barh([k for k, _ in items], [v for _, v in items], color=[GREY] * 8 + [HI])
for i, (k, v) in enumerate(items):
    ax.text(v + 5, i, str(v), va="center", fontsize=9)
ax.set_xlim(0, 470); ax.set_xticks([])
ax.spines["bottom"].set_visible(False)
save(fig, "01-standard-bar.png")

# 02 histogram -----------------------------------------------------------------------------
rng = np.random.default_rng(7)
days = 1 + rng.lognormal(mean=np.log(2.6), sigma=0.55, size=4000)
med, p95 = np.median(days), np.percentile(days, 95)
fig, ax = frame("02", f"Half of orders arrive within {med:.1f} days; the slowest 5% take more than {p95:.0f}",
                "Delivery time per order, days, 4,000 orders, last quarter, bins of 0.5 day")
bins = np.arange(0, 16.5, 0.5)
counts, edges = np.histogram(days, bins=bins)
cols = [HI if e >= p95 else GREY for e in edges[:-1]]
ax.bar(edges[:-1], counts, width=0.5, align="edge", color=cols, edgecolor="white", linewidth=0.3)
ax.axvline(med, color=DARK, linestyle="--", linewidth=1)
ax.text(med + 0.15, counts.max() * 0.95, f"median {med:.1f} d", fontsize=9)
ax.set_xlabel("days to deliver"); ax.set_ylabel("orders")
save(fig, "02-histogram.png")

# 03 grouped bar -----------------------------------------------------------------------------
prod = {"Skincare": (42, 25, 18), "Haircare": (20, 38, 15), "Fragrance": (30, 22, 41), "Make-up": (17, 19, 33)}
names = sorted(prod, key=lambda k: -sum(prod[k]))
countries = ["France", "Germany", "Spain"]
tops = [max(prod, key=lambda k: prod[k][i]) for i in range(3)]
fig, ax = frame("03", f"Each country has a different best seller: {tops[0].lower()} in France, "
                f"{tops[1].lower()} in Germany, {tops[2].lower()} in Spain",
                "Sales by product line and country, 2025, M EUR", size=(8, 4.8), left=0.08)
w = 0.26
for j, c in enumerate(countries):
    xs = np.arange(len(names)) + (j - 1) * w
    vals = [prod[n][j] for n in names]
    ax.bar(xs, vals, width=w, color=CAT[j], label=c)
    for x, v in zip(xs, vals):
        ax.text(x, v + 0.6, str(v), ha="center", fontsize=8)
ax.set_xticks(np.arange(len(names))); ax.set_xticklabels(names)
ax.set_yticks([]); ax.spines["left"].set_visible(False)
ax.legend(frameon=False, ncol=3, loc="upper right")
save(fig, "03-grouped-bar.png")

# 04 stacked 100% -----------------------------------------------------------------------------
regions = ["North", "East", "West", "South"]
chan = {"Stores": (120, 60, 30, 90), "Web": (40, 95, 60, 55), "Partners": (20, 30, 105, 25)}
owners = {c: regions[int(np.argmax(v))] for c, v in chan.items()}
shares = {c: max(v) / sum(v) * 100 for c, v in chan.items()}
fig, ax = frame("04", f"North owns stores ({shares['Stores']:.0f}%), East owns web ({shares['Web']:.0f}%), "
                f"West owns partners ({shares['Partners']:.0f}%)",
                "Share of each channel's 2025 sales by region, %", left=0.12)
order = ["Partners", "Web", "Stores"]
for i, c in enumerate(order):
    tot = sum(chan[c]); left = 0
    for j, r in enumerate(regions):
        v = chan[c][j] / tot * 100
        ax.barh(i, v, left=left, color=CAT[j], edgecolor="white", label=r if i == 0 else None)
        ax.text(left + v / 2, i, f"{v:.0f}%", ha="center", va="center", fontsize=9,
                color="white" if j < 3 else DARK)
        left += v
ax.set_yticks(range(3)); ax.set_yticklabels(order); ax.set_xticks([]); ax.set_xlim(0, 100)
ax.spines["bottom"].set_visible(False)
ax.legend(frameon=False, ncol=4, loc="lower center", bbox_to_anchor=(0.5, -0.17))
save(fig, "04-stacked-100.png")

# 05 ranking for a social post (the skill declines the radial form) -------------------------
off = {"Paris": 340, "Lyon": 210, "Lille": 150, "Nantes": 125, "Bordeaux": 95, "Toulouse": 80,
       "Strasbourg": 60, "Nice": 40}
total = sum(off.values()); it = sorted(off.items(), key=lambda kv: kv[1])
fig, ax = frame("05", f"Paris is our largest office: {it[-1][1]} people, {it[-1][1] / total * 100:.0f}% of the team",
                f"Headcount by office, {total:,} people in total", size=(6, 6), left=0.2, top=0.8)
ax.barh([k for k, _ in it], [v for _, v in it], color=[GREY] * 7 + [HI], height=0.7)
for i, (k, v) in enumerate(it):
    ax.text(v + 6, i, str(v), va="center", fontsize=11, fontweight="bold" if i == 7 else "normal")
ax.set_xlim(0, 400); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
save(fig, "05-ranking-for-social-post.png")

# 06 funnel -----------------------------------------------------------------------------------
st = [("Visitors", 5000), ("Accounts", 1200), ("Trials", 300), ("Purchases", 60)]
assert all(st[i][1] >= st[i + 1][1] for i in range(3)), "stages must be nested"
loss = [(st[i][1] - st[i + 1][1], 1 - st[i + 1][1] / st[i][1]) for i in range(3)]
fig, ax = frame("06", f"Sign-up loses the most people ({loss[0][0]:,}), but trial-to-purchase loses the "
                f"largest share ({loss[2][1] * 100:.0f}%)", "Visitors to buyers, last quarter, number of people",
                left=0.05)
for i, (n, v) in enumerate(st):
    y = 3 - i
    ax.barh(y, v, left=-v / 2 + 400, color=HI if i == 3 else GREY, height=0.75)
    ax.text(-2650, y, f"{n}\n{v:,}", ha="left", va="center", fontsize=9.5)
    if i:
        pv = v / st[i - 1][1] * 100
        ax.text(3000, y, f"{pv:.0f}% of previous\n({st[i - 1][1] - v:,} lost)", va="center", fontsize=8.5,
                color=HI if i == 3 else DARK)
ax.set_xlim(-2700, 4300); ax.set_ylim(-0.6, 4); ax.axis("off")
save(fig, "06-funnel.png")

# 07 candlestick ------------------------------------------------------------------------------
rng = np.random.default_rng(3)
day = dt.date(2025, 4, 1); dates = []
while len(dates) < 125:
    if day.weekday() < 5: dates.append(day)
    day += dt.timedelta(days=1)
launch = dt.date(2025, 6, 5); li = dates.index(launch)
price = 100.0; rows = []
for i, d in enumerate(dates):
    o = price
    drift = 0.35 if i >= li else 0.0
    c = o * (1 + rng.normal(drift / 100, 0.012))
    h = max(o, c) * (1 + abs(rng.normal(0, 0.006)))
    l = min(o, c) * (1 - abs(rng.normal(0, 0.006)))
    rows.append((o, h, l, c)); price = c
after = rows[li + 20][3] / rows[li - 1][3] * 100 - 100
fig, ax = frame("07", f"The share moved {after:+.0f}% in the 20 trading days after the launch",
                "Daily open, high, low, close, EUR, Apr-Aug 2025 (axis does not start at zero)", left=0.08)
for i, (o, h, l, c) in enumerate(rows):
    col = BLUE if c >= o else HI
    ax.plot([i, i], [l, h], color=col, linewidth=0.8)
    ax.add_patch(Rectangle((i - 0.35, min(o, c)), 0.7, max(abs(c - o), 0.05), color=col))
ax.axvline(li, color=DARK, linestyle="--", linewidth=1)
ax.text(li + 1, max(r[1] for r in rows) * 0.995, "Product launch, 5 June", fontsize=9, va="top")
ax.set_xlim(-1, len(rows)); ax.set_ylim(min(r[2] for r in rows) * 0.98, max(r[1] for r in rows) * 1.01)
ticks = [i for i, d in enumerate(dates) if d.day <= 3 and (i == 0 or dates[i - 1].month != d.month)]
ax.set_xticks(ticks); ax.set_xticklabels([dates[i].strftime("%b") for i in ticks])
ax.text(len(rows) - 1, ax.get_ylim()[0], "blue = closed up, orange = closed down", ha="right", fontsize=8,
        color="#666666", va="bottom")
save(fig, "07-candlestick.png")

# 08 Marimekko -------------------------------------------------------------------------------
seg = {"Large corporates": (38, (45, 15, 35, 5)), "Mid-market": (27, (38, 22, 32, 8)),
       "SMEs": (18, (30, 40, 22, 8)), "Public sector": (11, (20, 25, 50, 5)),
       "Start-ups": (6, (62, 10, 18, 10))}
prods = ["Software", "Hardware", "Services", "Other"]
pcol = [CAT[0], CAT[1], CAT[2], GREY]
assert sum(w for w, _ in seg.values()) == 100 and all(sum(m) == 100 for _, m in seg.values())
big2 = seg["Large corporates"][0] + seg["Mid-market"][0]
fig, ax = frame("08", f"Two segments make {big2}% of revenue, and software leads in both",
                "Column width = segment share of revenue; stack = product mix within the segment, %", left=0.04, bottom=0.2)
x = 0
for name, (w, mix) in seg.items():
    y = 0
    for j, m in enumerate(mix):
        ax.add_patch(Rectangle((x, y), w, m, facecolor=pcol[j], edgecolor="white", linewidth=1.5))
        if m >= 8 and w >= 10:
            ax.text(x + w / 2, y + m / 2, f"{m}%", ha="center", va="center", fontsize=8.5,
                    color="white" if j < 3 else DARK)
        y += m
    ax.text(x + w / 2, -3, f"{name}\n{w}%", ha="center", va="top", fontsize=7.5)
    x += w
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
for j, p in enumerate(prods):
    ax.add_patch(Rectangle((6 + j * 22, -24), 3, 4, facecolor=pcol[j], clip_on=False))
    ax.text(10 + j * 22, -22, p, va="center", fontsize=8.5, clip_on=False)
save(fig, "08-marimekko.png")

# 09 butterfly --------------------------------------------------------------------------------
sc = {"Pay": (3.1, 3.6), "Workload": (3.0, 3.3), "Management": (3.8, 3.7), "Career growth": (3.0, 3.5),
      "Flexibility": (4.1, 3.9), "Recognition": (3.4, 3.5), "Training": (3.6, 3.6),
      "Team spirit": (4.2, 4.1), "Inclusion": (3.2, 3.8), "Tools": (3.5, 3.4)}
tp = sorted(sc, key=lambda k: abs(sc[k][1] - sc[k][0]))
big = [k for k in sc if sc[k][1] - sc[k][0] >= 0.5]
fig, ax = frame("09", "Women rate " + ", ".join(k.lower() for k in sorted(big, key=lambda k: -(sc[k][1] - sc[k][0])))
                + " 0.5 points or more below men", "Average satisfaction by topic, scale 1-5, both sides on one scale",
                left=0.22)
for i, k in enumerate(tp):
    wv, mv = sc[k]; hi = abs(mv - wv) >= 0.5
    ax.barh(i, -wv, color=HI if hi else GREY, height=0.65)
    ax.barh(i, mv, color=BLUE if hi else LIGHT, height=0.65)
    ax.text(-wv - 0.08, i, f"{wv:.1f}", ha="right", va="center", fontsize=8.5)
    ax.text(mv + 0.08, i, f"{mv:.1f}", ha="left", va="center", fontsize=8.5)
ax.set_yticks(range(len(tp))); ax.set_yticklabels(tp)
ax.set_xlim(-5.5, 5.5); ax.set_xticks([]); ax.axvline(0, color=DARK, linewidth=0.8)
ax.spines["bottom"].set_visible(False); ax.spines["left"].set_visible(False)
ax.text(-2.7, len(tp) - 0.3, "Women", ha="center", fontweight="bold"); ax.text(2.7, len(tp) - 0.3, "Men", ha="center", fontweight="bold")
save(fig, "09-butterfly.png")

# 10 waterfall --------------------------------------------------------------------------------
steps = [("Price", -1.5), ("Volume", -0.8), ("Raw materials", -2.0), ("FX", 0.6), ("Savings", 0.7)]
start, end = 12.0, 9.0
assert abs(start + sum(v for _, v in steps) - end) < 1e-9
fig, ax = frame("10", "Raw materials (-2.0) and price (-1.5) explain the fall from 12.0 to 9.0 M EUR; "
                "FX and savings recover 1.3", "Operating profit bridge 2024 to 2025, M EUR", left=0.07)
labels = ["2024"] + [n for n, _ in steps] + ["2025"]
run = start
ax.bar(0, start, color=GREY); ax.text(0, start + 0.2, f"{start:.1f}", ha="center")
for i, (n, v) in enumerate(steps, 1):
    bot = run if v >= 0 else run + v
    ax.bar(i, abs(v), bottom=bot, color=BLUE if v > 0 else HI)
    ax.text(i, max(run, run + v) + 0.2, f"{v:+.1f}", ha="center")
    ax.plot([i - 0.4 - 0.2, i - 0.4], [run, run], color="#888888", linewidth=0.8)
    run += v
ax.bar(6, end, color=GREY); ax.text(6, end + 0.2, f"{end:.1f}", ha="center")
ax.set_xticks(range(7)); ax.set_xticklabels(labels, fontsize=9); ax.set_yticks([])
ax.spines["left"].set_visible(False); ax.set_ylim(0, 14)
save(fig, "10-waterfall.png")

# 11 lollipop ---------------------------------------------------------------------------------
rng = np.random.default_rng(11)
nps = np.round(rng.uniform(41, 48, 30), 1)
nps[[4, 17, 22, 8, 26]] = [41.0, 41.4, 41.8, 42.1, 42.3]
order = np.argsort(nps); avg = nps.mean()
low5 = set(order[:5].tolist())
gap5 = avg - nps[order[:5]].mean()
fig, ax = frame("11", f"The five lowest stores score {nps[order[0]]:.1f}-{nps[order[4]]:.1f} NPS, {gap5:.1f} points below the network average of {avg:.1f}",
                "Net Promoter Score by store, 30 stores. Axis 0-60: NPS can reach 100, scale shown to 60 so dots are readable",
                size=(7, 8.4), left=0.17, top=0.84)
for rank, idx in enumerate(order):
    col = HI if idx in low5 else GREY
    ax.plot([0, nps[idx]], [rank, rank], color=LIGHT, linewidth=1.2, zorder=1)
    ax.scatter(nps[idx], rank, color=col, s=36, zorder=2)
    ax.text(58, rank, f"{nps[idx]:.1f}", va="center", ha="right", fontsize=7.5)
ax.set_yticks(range(30)); ax.set_yticklabels([f"Store {i + 1:02d}" for i in order], fontsize=7.5)
ax.axvline(avg, color=DARK, linestyle="--", linewidth=0.9); ax.text(avg + 1, 30.2, f"average {avg:.1f}", ha="left", fontsize=8)
ax.set_xlim(0, 60); ax.set_ylim(-1, 31)
save(fig, "11-lollipop.png")

# 12 diverging --------------------------------------------------------------------------------
var = {"IT": 180, "Marketing": 95, "Operations": 60, "HR": 30, "Legal": 12, "Finance": -5, "Procurement": -20,
       "R&D": -45, "Sales": -60, "Facilities": -75, "Customer care": -110, "Logistics": -130, "Quality": -150,
       "Admin": -175, "Training": -210}
over = [k for k, v in var.items() if v > 0]
fig, ax = frame("12", f"{len(over)} departments are over budget, led by IT (+{var['IT']} k EUR); "
                f"{len(var) - len(over)} are under", "Actual minus budget by department, 2025, k EUR",
                size=(8, 5.4), left=0.17, top=0.82)
it = sorted(var.items(), key=lambda kv: kv[1])
for i, (k, v) in enumerate(it):
    ax.barh(i, v, color=HI if v > 0 else BLUE, height=0.7)
    ax.text(v + (6 if v > 0 else -6), i, f"{v:+d}", ha="left" if v > 0 else "right", va="center", fontsize=8)
ax.set_yticks(range(len(it))); ax.set_yticklabels([k for k, _ in it], fontsize=8.5)
ax.axvline(0, color=DARK, linewidth=0.8); ax.set_xlim(-270, 240); ax.set_xticks([])
ax.spines["bottom"].set_visible(False); ax.spines["left"].set_visible(False)
ax.text(120, -1.3, "over budget", color=HI, ha="center", fontsize=8.5); ax.text(-120, -1.3, "under budget", color=BLUE, ha="center", fontsize=8.5)
save(fig, "12-diverging-bar.png")

# 13 unit bar ---------------------------------------------------------------------------------
plants = {"Lyon": (1200, 600, 400), "Lille": (900, 700, 300), "Nantes": (800, 400, 500),
          "Bordeaux": (600, 500, 200), "Nice": (400, 300, 300), "Metz": (300, 200, 100)}
pn = ["Bread", "Pastry", "Cakes"]
tot = {k: sum(v) for k, v in plants.items()}
small2 = tot["Nice"] + tot["Metz"]
assert tot["Lyon"] > small2
fig, ax = frame("13", f"Lyon makes {tot['Lyon']:,} tonnes, more than Nice and Metz together ({small2:,})",
                "Tonnes produced per plant by product, 2025. One square = 100 tonnes", left=0.12, bottom=0.2)
for r, (k, v) in enumerate(plants.items()):
    y = len(plants) - 1 - r; x = 0
    for j, t in enumerate(v):
        for _ in range(t // 100):
            ax.add_patch(Rectangle((x + 0.06, y + 0.1), 0.88, 0.8, facecolor=[CAT[0], CAT[2], CAT[3]][j]))
            x += 1
    ax.text(x + 0.3, y + 0.5, f"{tot[k]:,} t", va="center", fontsize=9.5, fontweight="bold")
ax.set_yticks([len(plants) - 1 - r + 0.5 for r in range(len(plants))]); ax.set_yticklabels(list(plants))
ax.set_xlim(0, 28); ax.set_ylim(0, len(plants)); ax.set_xticks([])
ax.spines["bottom"].set_visible(False); ax.spines["left"].set_visible(False)
for j, p in enumerate(pn):
    ax.add_patch(Rectangle((2 + j * 7, -1.15), 0.8, 0.6, facecolor=[CAT[0], CAT[2], CAT[3]][j], clip_on=False))
    ax.text(3.1 + j * 7, -0.85, p, va="center", fontsize=9, clip_on=False)
save(fig, "13-unit-bar.png")

# 14 flat ranked bar (the backup the skill asks for; no map is drawn) --------------------------
dep = {"Nord": 2.6, "Paris": 2.1, "Bouches-du-Rhone": 2.0, "Rhone": 1.9, "Seine-Saint-Denis": 1.7, "Gironde": 1.7,
       "Hauts-de-Seine": 1.6, "Pas-de-Calais": 1.5, "Yvelines": 1.5, "Loire-Atlantique": 1.5,
       "Haute-Garonne": 1.5, "Val-de-Marne": 1.4, "Seine-et-Marne": 1.4, "Essonne": 1.3, "Herault": 1.2}
it = sorted(dep.items(), key=lambda kv: kv[1]); top3 = sum(v for _, v in it[-3:])
fig, ax = frame("14", f"Nord, Paris and Bouches-du-Rhone are the largest departements: {top3:.1f} M people",
                "Population, M people, 15 largest departements. Approximate values, replace with official figures. Flat backup: no map drawn",
                size=(8, 5.4), left=0.2, top=0.82)
ax.barh([k for k, _ in it], [v for _, v in it], color=[GREY] * 12 + [HI] * 3, height=0.7)
for i, (k, v) in enumerate(it):
    ax.text(v + 0.03, i, f"{v:.1f}", va="center", fontsize=8.5)
ax.set_xlim(0, 3); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
save(fig, "14-ranked-bar-backup-for-map.png")

# 15 bullet -----------------------------------------------------------------------------------
tm = {"North": 112, "Benelux": 106, "East": 104, "Centre": 99, "Paris": 97, "Lyon": 94, "West": 91,
      "South": 88, "Alps": 82, "Iberia": 73}
below = [k for k, v in tm.items() if v < 95]; above = [k for k, v in tm.items() if v > 105]
fig, ax = frame("15", f"{len(below)} of 10 teams are below 95% of target; {len(above)} are above 105%",
                "Quarterly result as % of target. Bands: below 95, 95-105 close, above 105", size=(8, 5.2), left=0.14, top=0.82)
it = sorted(tm.items(), key=lambda kv: kv[1])
for i, (k, v) in enumerate(it):
    for a, b, c in ((0, 95, "#E3E3E3"), (95, 105, "#EFEFEF"), (105, 130, "#F7F7F7")):
        ax.barh(i, b - a, left=a, color=c, height=0.8, zorder=0)
    ax.barh(i, v, color=HI if v < 95 else DARK, height=0.28, zorder=2)
    ax.plot([100, 100], [i - 0.4, i + 0.4], color="black", linewidth=2, zorder=3)
    ax.text(129, i, f"{v}%", va="center", ha="right", fontsize=8.5, zorder=4)
ax.set_yticks(range(len(it))); ax.set_yticklabels([k for k, _ in it])
ax.set_xlim(0, 130); ax.set_xticks([0, 50, 100]); ax.set_xticklabels(["0", "50", "100 = target"])
ax.spines["left"].set_visible(False)
save(fig, "15-bullet.png")
print("done", len(os.listdir(OUT)), "files")
