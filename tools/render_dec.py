"""Carousels for 22 and 24 December 2026 (no shadows or glows)."""
import asyncio
import r2lib
r2lib.CSS = r2lib.CSS.replace("text-shadow:0 0 60px rgba(212,255,58,.35);", "")
from r2lib import page as _page, hbars as _hb, BLUE, CYAN, LIME, HTML
from next_lib import tiles
from pathlib import Path
from playwright.async_api import async_playwright
OUT = Path("/home/claude/work/out"); OUT.mkdir(exist_ok=True)
def page(*a, **k): return _page(*a, **k)
def hbars(*a, **k): return _hb(*a, **k).replace(' filter="url(#gl)"', "")
INK, MUT, DM = "#0A1230", "#56618A", "#8C97B8"

def art_two_lines():
    s = '<svg width="912" height="380" viewBox="0 0 912 380">'
    s += f'<line x1="0" y1="340" x2="912" y2="340" stroke="{DM}" stroke-opacity=".4" stroke-width="2"/>'
    s += f'<polyline points="0,300 220,300 220,250 440,250 440,200 660,200 660,170 900,170" fill="none" stroke="{CYAN}" stroke-width="5"/>'
    s += f'<polyline points="0,280 200,262 400,210 600,140 800,90 900,60" fill="none" stroke="{LIME}" stroke-width="7"/>'
    s += f'<circle cx="900" cy="60" r="12" fill="{LIME}"/><circle cx="900" cy="170" r="10" fill="{CYAN}"/>'
    s += f'<text x="0" y="40" font-family="JB" font-size="20" fill="{LIME}" letter-spacing="3">RETURNS</text>'
    s += f'<text x="0" y="74" font-family="JB" font-size="20" fill="{CYAN}" letter-spacing="3">RATES</text>'
    s += f'<text x="0" y="375" font-family="JB" font-size="16" fill="{DM}" letter-spacing="2">ILLUSTRATIVE</text>'
    return s + "</svg>"

def art_three_regions():
    s = '<svg width="912" height="300" viewBox="0 0 912 300">'
    for i, (r, n) in enumerate([("AMERICAS", "01"), ("EUROPE", "02"), ("ASIA PACIFIC", "03")]):
        x = i * 308
        s += f'<rect x="{x}" y="20" width="296" height="230" fill="none" stroke="{CYAN}" stroke-opacity=".5" stroke-width="2"/>'
        s += f'<rect x="{x+24}" y="{200-i*40}" width="60" height="{30+i*40}" fill="{LIME}"/>'
        s += f'<text x="{x+24}" y="60" font-family="JB" font-size="18" fill="{CYAN}" letter-spacing="2">{n}</text>'
        s += f'<text x="{x+24}" y="285" font-family="JB" font-size="20" fill="#F4F7FF" letter-spacing="3">{r}</text>'
    return s + "</svg>"

def art_procure():
    s = '<svg width="912" height="330" viewBox="0 0 912 330">'
    rows = [("CHILLERS", 0, 420), ("SWITCHGEAR", 40, 400), ("LIFTS", 80, 440), ("MAIN CONTRACT", 360, 552)]
    for i, (lab, x0, w) in enumerate(rows):
        y = 20 + i * 76
        hi = lab != "MAIN CONTRACT"
        s += f'<text x="0" y="{y+30}" font-family="JB" font-size="19" fill="{INK if hi else MUT}" letter-spacing="2">{lab}</text>'
        s += f'<rect x="{260+x0*0.65:.0f}" y="{y+6}" width="{w*0.95:.0f}" height="34" fill="{BLUE if hi else "none"}" stroke="{BLUE}" stroke-width="2" {"" if hi else "stroke-dasharray=\"8 6\""}/>'
    s += f'<line x1="494" y1="0" x2="494" y2="320" stroke="{INK}" stroke-width="2" stroke-dasharray="4 6"/>'
    s += f'<text x="504" y="325" font-family="JB" font-size="16" fill="{MUT}" letter-spacing="2">CONTRACT AWARD - ILLUSTRATIVE</text>'
    return s + "</svg>"

def art_twins():
    s = '<svg width="912" height="430" viewBox="0 0 912 430">'
    for i, (city, who, a) in enumerate([("KATOWICE", "OCCUPIER", "8,500 sq m"), ("MILAN", "INVESTOR", "8,600 sq m")]):
        x = 20 + i * 470
        fill = BLUE if i == 0 else "none"
        s += f'<rect x="{x}" y="10" width="400" height="330" fill="{fill}" fill-opacity=".9" stroke="{BLUE}" stroke-width="3"/>'
        for r in range(4):
            s += f'<line x1="{x}" y1="{10+82*(r+1)}" x2="{x+400}" y2="{10+82*(r+1)}" stroke="{"#FFFFFF" if i==0 else BLUE}" stroke-opacity=".5" stroke-width="2"/>'
        s += f'<text x="{x}" y="382" font-family="SG" font-weight="700" font-size="34" fill="{INK}">{city}</text>'
        s += f'<text x="{x}" y="418" font-family="JB" font-size="19" fill="{MUT}" letter-spacing="2">{who} - {a}</text>'
    s += f'<text x="456" y="190" text-anchor="middle" font-family="SG" font-weight="700" font-size="60" fill="{BLUE}">=</text>'
    return s + "</svg>"

def art_density():
    s = '<svg width="912" height="420" viewBox="0 0 912 420">'
    s += f'<rect x="10" y="10" width="892" height="400" fill="none" stroke="{CYAN}" stroke-opacity=".5" stroke-width="2"/>'
    for r in range(6):
        for c in range(18):
            s += f'<rect x="{30+c*36}" y="{30+r*42}" width="24" height="26" fill="{CYAN}" fill-opacity=".55"/>'
    s += f'<rect x="700" y="30" width="182" height="120" fill="{LIME}"/><text x="712" y="64" font-family="JB" font-size="17" fill="#070B1A" letter-spacing="2">MEETING</text>'
    s += f'<rect x="700" y="166" width="86" height="86" fill="none" stroke="{LIME}" stroke-width="3"/><rect x="796" y="166" width="86" height="86" fill="none" stroke="{LIME}" stroke-width="3"/>'
    s += f'<text x="712" y="276" font-family="JB" font-size="17" fill="{LIME}" letter-spacing="2">BOOTHS</text>'
    s += f'<rect x="30" y="300" width="852" height="90" fill="{LIME}" fill-opacity=".9"/><text x="50" y="352" font-family="JB" font-size="19" fill="#070B1A" letter-spacing="3">KITCHEN - WELCOME - TOUCHDOWN</text>'
    return s + "</svg>"

S1 = "Sources: Federal Reserve, FOMC, 9 Dec 2026; Cushman &amp; Wakefield, Outlook 2027 (Europe, US and Canada, Asia Pacific)"
D22 = [
    page("d", "2027 outlook - three regions", "1/6",
         '<h1 class="xl">Dearer money.<br><em>Better returns.</em></h1>'
         '<div class="sub">The Fed raised rates on 9 December. Two days later, the 2027 outlook for Europe pointed up. <b>How do both hold?</b></div>'
         f'<div class="art">{art_two_lines()}</div>'),
    page("l", "Rates", "2/6",
         '<div class="grow"></div><div class="big" style="font-size:210px">4.00-4.25%</div>'
         '<h1 style="font-size:62px;margin-top:40px">The Fed range after <em>the second rise in three meetings.</em></h1>'
         '<div class="sub">Projections point to two more rises in 2027.</div><div class="grow"></div>', "Source: Federal Reserve, FOMC statement and projections, 9 Dec 2026"),
    page("d", "Americas - supply is thin", "3/6",
         '<div class="grow"></div><div class="big">7.1m</div>'
         '<h1 style="font-size:62px;margin-top:40px">sq ft of US office completions through Q3 2026. <em>The lowest in more than 30 years.</em></h1>'
         '<div class="grow"></div>', "Source: Cushman &amp; Wakefield, US and Canada Outlook 2027, 3 Dec 2026"),
    page("l", "Europe and US - income does the work", "4/6",
         '<h1>Total return<br><em>forecasts</em></h1><div class="sub">Driven mainly by property income, not by rate cuts.</div>'
         f'<div class="art">{hbars([("Europe, all property, 2026", 5.8, "5.8%", False), ("Europe, all property, 2027", 7.6, "7.6%", True), ("European offices, 2027", 8.2, "8.2%", True), ("US, a year, 2027-2030", 8.7, "~8.7%", True)], 9, False)}</div>', S1),
    page("d", "Asia Pacific - growth has a centre", "5/6",
         '<h1>The fastest <em>growth</em><br>is still in the east.</h1>'
         f'<div class="art">{hbars([("Property returns, 2026", 5.1, "5.1%", False), ("Property returns, 2027", 6.4, "6.4%", True)], 7, True)}</div>'
         + tiles([("4.1%", "GDP growth forecast for 2027"), ("+1.3 pts", "returns, 2027 vs 2026")], 2), "Source: Cushman &amp; Wakefield, Asia Pacific Outlook 2027, 3 Dec 2026"),
    page("l", "From the project side", "6/6",
         '<h1 style="font-size:76px">Rates set the mood.<br><em>Income sets the value.</em></h1>'
         '<div class="sub">When every month of delay carries interest, long-lead plant is bought early, often before the main contract.</div>'
         f'<div class="art">{art_procure()}</div>'
         '<div class="sub" style="margin-top:0;margin-bottom:30px"><b>Which region are you most confident about for 2027?</b></div>'),
]

S2 = "Sources: Eurobuild CEE, 7 Dec 2026; ANSA, 11 Dec 2026; Cushman &amp; Wakefield, Global Office Supply, Nov 2026"
D24 = [
    page("l", "Europe - offices", "1/6",
         '<h1 style="font-size:92px">Two offices. One week.<br><em>The same 8,500 sq m.</em></h1>'
         f'<div class="art">{art_twins()}</div>'),
    page("d", "Katowice - the occupier", "2/6",
         '<div class="grow"></div><div class="big">~900</div>'
         '<h1 style="font-size:62px;margin-top:40px">people in Warta\'s new office in Katowice, <em>opened on 7 December.</em></h1>'
         '<div class="grow"></div>' + tiles([("8,500", "sq m on four floors"), ("2+ yrs", "from start to opening"), ("2028", "next office already planned")], 3, 50),
         "Source: Eurobuild CEE, 7 Dec 2026"),
    page("l", "Milan - the investor", "3/6",
         '<div class="grow"></div><div class="big" style="font-size:230px">EUR 120m</div>'
         '<h1 style="font-size:60px;margin-top:40px">for Palazzo Ferrania: 8,600 sq m by Gio Ponti, <em>built in 1936-1942.</em></h1>'
         '<div class="grow"></div>' + tiles([("2021", "redeveloped"), ("100%", "let"), ("~14,000", "EUR per sq m, my calculation")], 3, 50),
         "Source: ANSA via Soldionline, 11 Dec 2026; IPE Real Assets"),
    page("d", "New supply is years away", "4/6",
         '<div class="grow"></div><div class="big">2029</div>'
         '<h1 style="font-size:64px;margin-top:40px">Before building new offices in Europe is <em>expected to pay again.</em></h1>'
         '<div class="sub">Then add two to four years on site. Mid-size companies reach quality through existing buildings, planned early.</div><div class="grow"></div>',
         "Source: Cushman &amp; Wakefield, Global Office Supply, Nov 2026"),
    page("l", "From the project side", "5/6",
         '<h1>Divide the area<br>by the <em>headcount.</em></h1>'
         '<div class="sub">8,500 sq m for nearly 900 people is <b>under 10 sq m each.</b> At that density, meeting rooms, booths and kitchens are drawn before the first desk.</div>'
         f'<div class="art">{art_density().replace(CYAN, BLUE).replace(LIME, BLUE).replace("#070B1A", "#FFFFFF")}</div>', "My calculation from Eurobuild CEE figures"),
    page("d", "Your turn", "6/6",
         '<div class="grow"></div><h1 class="xl" style="font-size:100px">The middle of the market is <em>not waiting for cranes.</em></h1>'
         '<div class="sub">What matters more for your next office: <b>the address or the floor plate?</b></div><div class="grow"></div>', S2),
]

SETS = {"post_2026-12-22_three-regions": D22, "post_2026-12-24_two-offices-8500": D24}

async def run():
    from PIL import Image
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, slides in SETS.items():
            shots = []
            for i, h in enumerate(slides, 1):
                f = HTML / f"{name}_{i}.html"; f.write_text(h, encoding="utf-8")
                await pg.goto(f.as_uri(), wait_until="networkidle"); await pg.evaluate("document.fonts.ready")
                o = OUT / f"{name}_{i}.png"; await pg.screenshot(path=str(o)); shots.append(o)
            ims = [Image.open(s).convert("RGB") for s in shots]
            ims[0].save(OUT / f"{name}.pdf", save_all=True, append_images=ims[1:], resolution=150, quality=85)
            sh = Image.new("RGB", (432*3, 540*2), "white")
            for i, im in enumerate(ims): sh.paste(im.resize((432, 540)), ((i % 3)*432, (i//3)*540))
            sh.save(OUT / f"sheet_{name}.png")
        await b.close()

asyncio.run(run())
