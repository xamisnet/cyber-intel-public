#!/usr/bin/env python3
"""Generate magic-quadrant-style 2x2 charts (PIL) for the weekly quadrant report — 2026-08-30 edition."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.expanduser("~/ai-cyber-horizon/reports/assets")
os.makedirs(OUT, exist_ok=True)

def get_font(size):
    for path in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

# X = maturity / enterprise-readiness, Y = AI-nativeness / innovation. (label, X, Y)
CLUSTERS = {
 "A": ("Agent Control-Plane / Agent Security Platform (17)", [
    ("Palo Alto AIRS (Santa Clara)", 92, 74),
    ("Cisco (San Jose)", 90, 70),
    ("Rubrik Agent Identity (Palo Alto)", 86, 62),
    ("Cyera (NYC)", 84, 60),
    ("Onyx (NYC/TLV)", 74, 86),
    ("Zenity (TLV/NYC)", 70, 84),
    ("Reco (TLV/NYC)", 64, 70),
    ("Noma (NYC)", 60, 66),
    ("Britive ARC (LA)", 56, 70),
    ("Hush (TLV)", 54, 78),
    ("NeuralTrust (Barcelona)", 50, 76),
    ("Runlayer (NYC)", 50, 72),
    ("Straiker (Mtn View)", 46, 78),
    ("Zero Networks (NYC)", 42, 62),
    ("Helmet (DC)", 38, 60),
    ("Neo (NYC)", 36, 72),
    ("Trent AI (London)", 34, 74),
 ]),
 "B": ("AI-Native SOC / Agentic SecOps & SIEM (19)", [
    ("Google Cloud (Mtn View)", 90, 80),
    ("Fortinet (Sunnyvale)", 88, 66),
    ("Sophos Fusion (Oxford)", 84, 64),
    ("Securonix (Richardson)", 82, 70),
    ("Cato (TLV)", 80, 60),
    ("BlueVoyant (NYC)", 78, 64),
    ("Stellar (San Jose)", 76, 68),
    ("Kai (San Jose)", 72, 84),
    ("Dropzone (Seattle)", 70, 78),
    ("Tenable (Columbia MD)", 68, 66),
    ("7AI (Boston)", 62, 80),
    ("Surf AI (NYC)", 60, 70),
    ("Simbian (Mtn View)", 58, 78),
    ("Abstract (Palo Alto)", 56, 74),
    ("Corma (TLV/SF)", 52, 88),
    ("Prophet (Palo Alto)", 52, 82),
    ("Crogl (Albuquerque)", 50, 72),
    ("Qevlar (Paris)", 48, 62),
    ("PRE (San Jose)", 26, 44),
 ]),
 "C": ("AI Identity / NHI / Agent Access (6)", [
    ("1Password (Toronto)", 88, 56),
    ("Obsidian (Palo Alto)", 76, 76),
    ("Oasis (NYC/TLV)", 74, 82),
    ("SailPoint Agentic Fabric (Austin)", 70, 58),
    ("Oak (TLV)", 56, 82),
    ("Token (Brooklyn)", 48, 64),
 ]),
 "D": ("AI-Native Endpoint Security (3)", [
    ("Glow (Palo Alto)", 58, 82),
    ("Ent.AI (Santa Clara)", 54, 88),
    ("Bloom (TLV)", 44, 74),
 ]),
 "E": ("AI Offensive / Continuous Pentest & AppSec (12)", [
    ("Horizon3 (SF)", 88, 86),
    ("Snyk (Boston)", 84, 66),
    ("Bugcrowd (SF)", 82, 58),
    ("Armadin (SF)", 72, 92),
    ("Zafran (NYC/TLV)", 70, 74),
    ("RunSybil (SF)", 66, 88),
    ("Astelia (NYC)", 62, 80),
    ("Escape (Paris)", 60, 78),
    ("Tuskira (Pleasanton)", 58, 60),
    ("Novee (TLV)", 52, 78),
    ("ZeroPath (SF)", 50, 84),
    ("MindFort (unknown)", 26, 70),
 ]),
 "F": ("LLM/GenAI AppSec, MCP & AI Runtime Security (14)", [
    ("Microsoft (Redmond)", 90, 78),
    ("OpenAI Daybreak (SF)", 88, 92),
    ("Varonis Atlas (Miami)", 80, 68),
    ("HiddenLayer (Austin)", 76, 76),
    ("Apiiro (NYC)", 74, 70),
    ("Oligo (TLV)", 72, 82),
    ("WitnessAI (Mtn View)", 66, 72),
    ("CodeRabbit (SF)", 62, 80),
    ("Sweet Security (TLV)", 60, 78),
    ("Aurascape (Santa Clara)", 58, 82),
    ("Backslash (TLV)", 52, 68),
    ("Pillar (TLV)", 50, 72),
    ("Mindgard (London)", 48, 64),
    ("AIM Intel (Seoul)", 42, 70),
 ]),
 "G": ("AI Email / Phishing & Social Engineering (2)", [
    ("Adaptive Security (SF)", 70, 78),
    ("AegisAI (NYC)", 60, 72),
 ]),
 "H": ("AI GRC / Human-Risk / Trust & Safety / Controls (10)", [
    ("Alice (TLV/SF)", 78, 70),
    ("Living Security (Austin)", 72, 68),
    ("Geordie AI (London)", 62, 66),
    ("Discern (Sunnyvale)", 60, 66),
    ("Reach (SF)", 56, 64),
    ("Balance Theory (Columbia MD)", 54, 62),
    ("Veraify (Mtn View)", 50, 64),
    ("Mimecast ARC (Lexington MA)", 48, 56),
    ("Fravity (Austin)", 46, 70),
    ("Primary (unknown)", 38, 58),
 ]),
 "I": ("AI DLP / Agent Data Security (2)", [
    ("Cyberhaven Flow (Mtn View)", 74, 72),
    ("Above Security (TLV/SF)", 56, 78),
 ]),
 "J": ("AI Visibility, Intel & Runtime Enablers / Data Pipeline (4)", [
    ("Cribl (SF)", 84, 60),
    ("Realm.Security (Boston)", 62, 70),
    ("Mallory (Austin)", 56, 82),
    ("Hazmat (OSS)", 32, 84),
 ]),
 "K": ("Cloud & Infrastructure Security AI (3)", [
    ("Native (Seattle)", 66, 80),
    ("Dawnguard (Amsterdam)", 52, 76),
    ("Cylake (Sunnyvale)", 40, 84),
 ]),
 "L": ("Enterprise AI-Security Services / Consulting (1)", [
    ("Accenture Cyber.ai (Dublin)", 88, 54),
 ]),
}

def draw(chart_letter, title, points):
    W, H = 1100, 1050
    M = 130
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f_title = get_font(26); f_ax = get_font(20); f_pt = get_font(19); f_hq = get_font(15)

    d.rectangle([M, M, W-M, H-M], fill="#ffffff")
    midx, midy = (W//2), (H//2)
    d.rectangle([midx, M, W-M, midy], fill="#eef7ee")   # high mat, high inn
    d.rectangle([M, M, midx, midy], fill="#f4f4f4")     # low mat, high inn
    d.rectangle([midx, midy, W-M, H-M], fill="#e8f0f7") # high mat, low inn
    d.rectangle([M, midy, midx, H-M], fill="#f7f2ec")   # low mat, low inn

    d.line([(M, midy), (W-M, midy)], fill="#333333", width=2)
    d.line([(midx, M), (midx, H-M)], fill="#333333", width=2)
    d.text((M, H-M+12), "Low enterprise-readiness", font=f_ax, fill="#444444", anchor="ls")
    d.text((W-M, H-M+12), "High enterprise-readiness", font=f_ax, fill="#444444", anchor="rs")
    d.text((M+8, M-4), "High AI-nativeness / innovation", font=f_ax, fill="#444444", anchor="ls")
    d.text((M+8, H-40), "Low AI-nativeness", font=f_ax, fill="#444444", anchor="ls")
    d.text((midx+8, M+8), "Leaders", font=f_hq, fill="#2a7a2a", anchor="la")
    d.text((M+8, M+8), "Visionaries", font=f_hq, fill="#555555", anchor="la")
    d.text((midx+8, midy+8), "Established", font=f_hq, fill="#2a5a8a", anchor="la")
    d.text((M+8, midy+8), "Niche / Watch", font=f_hq, fill="#885522", anchor="la")

    for label, x, y in points:
        px = M + (x/100.0)*(W-2*M)
        py = H - M - (y/100.0)*(H-2*M)
        r = 10
        d.ellipse([px-r, py-r, px+r, py+r], fill="#1f6fb2", outline="#0b3d66", width=2)
        d.text((px+14, py-10), label, font=f_pt, fill="#111111", anchor="la")

    d.text((M, 20), f"Cluster {chart_letter} — {title}", font=f_title, fill="#0b3d66", anchor="la")
    d.text((M, 60), "X = maturity / enterprise-readiness   ·   Y = AI-nativeness / innovation   ·   HQ annotated", font=f_hq, fill="#555555", anchor="la")

    path = os.path.join(OUT, f"cluster{chart_letter}.png")
    img.save(path)
    print("saved", path, os.path.getsize(path))

for k, (title, pts) in CLUSTERS.items():
    draw(k, title, pts)
print("done")
