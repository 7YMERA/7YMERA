#!/usr/bin/env python3
"""Passions card: a reactor powers a city, a train crosses it, people cross a safe street. Edit, run `python3 scripts/make_passions.py`, commit passions.svg.
Animation is CSS inside the SVG (GitHub plays it in an <img>); it stops for people who ask for reduced motion."""
import os, random
random.seed(7)
W, H, G = 1000, 400, 300
p = []
def r(x, y, w, h, f, rx=0, extra=""): p.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{f}" {extra}/>')
for _ in range(60): r(random.randint(0, W), random.randint(0, 170), 1.6, 1.6, "#dcebff", 0, f'opacity="{random.uniform(.2, .8):.2f}"')
# city
def tower(x, w, h, tip=0):
    r(x, G - h, w, h, "#142a55", 2)
    if tip: p.append(f'<path d="M{x} {G-h}L{x+w/2:g} {G-h-tip}L{x+w} {G-h}z" fill="#142a55"/>')
    for yy in range(G - h + 8, G - 44, 12):
        for xx in range(x + 5, x + w - 6, 9):
            if random.random() < .62: r(xx, yy, 5, 6, random.choice(["#ffd98a", "#dff0ff"]), 0, f'class="l{random.randint(0, 5)}"' if random.random() < .14 else "")
for i in range(11): tower(318 + i * 34, 28, random.randint(70, 130))
tower(470, 26, 196, 40); tower(512, 26, 196, 40); r(496, G - 110, 16, 5, "#29497f"); tower(618, 32, 216, 58); tower(388, 30, 160)
# reactor: pool, fuel, Cherenkov glow, tower and steam
r(36, 128, 158, G - 122, "#93a4bf", 14); r(44, 138, 142, G - 138, "#041a40", 9)
p.append('<circle class="glow" cx="115" cy="238" r="74" fill="url(#ch)"/>')
for i in range(5): r(62 + i * 23, 206, 13, 74, "#7fd8ff", 2, 'opacity=".85"')
for i in range(4): r(75.5 + i * 23, 96, 8, 112, "#d9e2f0", 2, 'class="rod"')
p.append(f'<path d="M212 {G}Q236 {G-76} 222 {G-136}H292Q278 {G-76} 302 {G}z" fill="#c5d2e6"/>')
for i in range(5): p.append(f'<circle class="st" style="animation-delay:{-i*1.4}s" cx="257" cy="{G-142}" r="18" fill="#eef4ff"/>')
# viaduct and train
for x in range(320, 700, 62): r(x, G - 34, 7, 34, "#4d6590")
r(306, G - 38, 394, 6, "#6c83ac")
p.append('<g clip-path="url(#tr)"><g class="train">')
for i in range(3):
    r(i * 60, G - 60, 57, 21, "#f3f7ff", 6); r(i * 60 + 2, G - 45, 53, 3, "#ffb52e")
    for j in range(4): r(i * 60 + 6 + j * 12, G - 56, 9, 8, "#2f5fae", 1)
p.append('</g></g>')
# street
cols = ["#39507f", "#2f6a78", "#7a6040", "#54609a"]
for i in range(4):
    x = 712 + i * 72; r(x, 196, 70, 104, cols[i]); r(x - 1, 190, 72, 7, "#1b2a4c"); r(x + 5, 262, 60, 38, "#0d1833"); r(x + 3, 251, 64, 11, ["#1f6fd6", "#c8442b", "#0f7d6c", "#d18a12"][i])
    for j in range(3): r(x + 9 + j * 19, 210, 13, 24, "#ffd98a" if (i + j) % 3 else "#22335c", 6)
r(700, G, 300, 20, "#a3aec6"); r(700, G + 20, 300, 80, "#27314a"); r(806, G + 20, 92, 80, "#8d5a3a")
for i in range(4): r(814, G + 24 + i * 20, 76, 10, "#fff")
r(0, G, 700, 100, "#071630")
def man(x, c, cls, d): p.append(f'<g class="{cls}" style="animation-delay:{d}s"><g transform="translate({x} {G+14})"><path d="M-2-14V0M3-14V0" stroke="#0b1530" stroke-width="4" stroke-linecap="round"/><rect x="-7" y="-34" width="14" height="22" rx="6" fill="{c}"/><circle cy="-40" r="6.5" fill="#b9805a"/></g></g>')
man(832, "#ffb52e", "cross", 0); man(854, "#5fd0b9", "cross", -.5); man(876, "#e2573d", "cross", -1); man(730, "#6aa8ff", "walk", 0); man(700, "#e9eef7", "walk", -5)
for x in (742, 950): r(x, G - 46, 6, 50, "#6b4a30"); p.append(f'<g fill="#1f6048"><circle cx="{x-12}" cy="{G-56}" r="18"/><circle cx="{x+16}" cy="{G-58}" r="19"/><circle cx="{x+3}" cy="{G-74}" r="21"/></g>')
F = "font-family=\"'Segoe UI','Helvetica Neue',Arial,sans-serif\""
for x, a, b in [(36, "Nuclear energy", "A few rods, a whole city."), (318, "Trains", "KTM, LRT, MRT. All of them."), (712, "Safe streets", "")]:
    if b: p.append(f'<text x="{x}" y="346" {F} font-size="26" font-weight="800" fill="#fff">{a}</text><text x="{x}" y="373" {F} font-size="17" fill="#b6cbea">{b}</text>')
p.append(f'<g {F}><rect x="700" y="20" width="282" height="64" rx="14" fill="#071630" fill-opacity=".85"/><text x="716" y="48" font-size="24" font-weight="800" fill="#fff">Safe streets</text><text x="716" y="71" font-size="16" fill="#b6cbea">For people walking, first.</text></g>')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="A glowing blue nuclear reactor powers Kuala Lumpur, a train crosses the city, and people walk over a raised crossing on a safe street.">
<style>.glow{{animation:g 3.6s ease-in-out infinite alternate}}@keyframes g{{from{{opacity:.55}}to{{opacity:1}}}}.rod{{animation:rd 7.2s ease-in-out infinite alternate}}@keyframes rd{{from{{transform:translateY(8px)}}to{{transform:translateY(-22px)}}}}.st{{animation:s 7s linear infinite}}@keyframes s{{from{{transform:translate(0,0);opacity:.55}}to{{transform:translate(30px,-110px);opacity:0}}}}.train{{animation:t 9s linear infinite}}@keyframes t{{from{{transform:translateX(110px)}}to{{transform:translateX(712px)}}}}.cross{{animation:c 8s linear infinite alternate}}@keyframes c{{0%,18%{{transform:translateY(0)}}82%,100%{{transform:translateY(78px)}}}}.walk{{animation:w 16s linear infinite}}@keyframes w{{from{{transform:translateX(-40px)}}to{{transform:translateX(330px)}}}}.l0,.l1,.l2,.l3,.l4,.l5{{animation:b 5s steps(1) infinite}}.l1{{animation-delay:-1s}}.l2{{animation-delay:-2s}}.l3{{animation-delay:-3s}}.l4{{animation-delay:-4s}}@keyframes b{{0%{{opacity:1}}60%{{opacity:.12}}}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.train{{transform:translateX(420px)}}}}</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#040b1c"/><stop offset="1" stop-color="#0c2350"/></linearGradient><radialGradient id="ch"><stop offset="0" stop-color="#8fe6ff" stop-opacity=".95"/><stop offset=".45" stop-color="#1878ff" stop-opacity=".7"/><stop offset="1" stop-color="#0028a0" stop-opacity="0"/></radialGradient><clipPath id="all"><rect width="{W}" height="{H}" rx="18"/></clipPath><clipPath id="tr"><rect x="306" y="{G-70}" width="394" height="40"/></clipPath></defs>
<g clip-path="url(#all)"><rect width="{W}" height="{H}" fill="url(#bg)"/>{"".join(p)}</g></svg>'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "passions.svg"), "w", encoding="utf-8").write(svg)
