#!/usr/bin/env python3
"""Build the credential profile page for Anu Alli from scraped source data."""
import html
import os

OUT = "/Users/anualli/.hermes/cache/scratch/alex-credentials/index.html"

credly = [
    dict(
        name="CompTIA Security+ ce Certification", issuer="CompTIA",
        issued="Aug 20, 2026", expires="Aug 20, 2029", image="assets/sq-comptia-security-plus.png",
        skills=["Access Control", "Cryptography", "Cyber Forensics", "Data Security", "Firewall Configuration",
                "Malware Identification", "Network Security", "Security Management", "Threat Detection", "Threat Management"],
        url="https://www.credly.com/badges/c17757f0-de65-4e8b-90ad-90f3bc7122c9",
    ),
    dict(
        name="CCNA", issuer="Cisco",
        issued="Nov 24, 2024", expires="Nov 24, 2027", image="assets/sq-ccna.png",
        skills=["Network Fundamentals", "IP Services", "Core Routing", "Network Access", "Security Fundamentals",
                "Automation", "Programmability", "High Availability"],
        url="https://www.credly.com/badges/d69ec60f-34b2-4279-98a0-7901488d6a1f",
    ),
    dict(
        name="CompTIA IT Operations Specialist – CIOS Stackable Certification", issuer="CompTIA",
        issued="Aug 7, 2026", expires="Aug 20, 2029", image="assets/sq-cios.png",
        skills=["Cloud Networking", "Hardware Troubleshooting", "Help Desk", "Linux", "Network Management",
                "Operating Systems", "Routing and Switching", "Systems Administration", "Technical Support", "Virtualization"],
        url="https://www.credly.com/badges/b17fbb88-8fd3-449c-8e00-ff5bef9c12e4",
    ),
    dict(
        name="CompTIA Network+ ce Certification", issuer="CompTIA",
        issued="Aug 7, 2026", expires="Aug 20, 2029", image="assets/sq-comptia-network-plus.png",
        skills=["DNS", "DHCP", "Network Security", "Network Troubleshooting", "Routing and Switching",
                "Virtual Private Networking (VPN)", "Virtualization", "Wireless Networks", "Vulnerability Management"],
        url="https://www.credly.com/badges/0a9dc3c9-1490-4317-a404-64ea30a71471",
    ),
    dict(
        name="Linux Essentials Certificate", issuer="Linux Professional Institute",
        issued="May 29, 2026", expires=None, image="assets/sq-lpi-linux-essentials.png",
        skills=["Bash", "Command Line", "File Permissions", "Linux User Management", "Open Source Software",
                "Shell Scripting", "Security"],
        url="https://www.credly.com/badges/aff8c88c-c5d7-453b-9448-7424c5f31198",
    ),
    dict(
        name="AWS Certified Solutions Architect – Associate", issuer="AWS Training and Certification",
        issued="Mar 29, 2026", expires="Mar 29, 2029", image="assets/sq-aws-saa.png",
        skills=["AWS Cloud", "Cloud Architecture", "Cloud Infrastructure", "Cloud Services", "Cloud Data"],
        url="https://www.credly.com/badges/b874e8f3-8d4b-451c-9bd1-812c6f0f144a",
    ),
    dict(
        name="AWS Certified Cloud Practitioner", issuer="AWS Training and Certification",
        issued="Dec 14, 2024", expires="Mar 29, 2029", image="assets/sq-aws-ccp.png",
        skills=["AWS Cloud", "Cloud Computing", "Cloud Platform", "Cloud Services"],
        url="https://www.credly.com/badges/07a53cae-652f-4533-8d5e-a81d5046a578",
    ),
]

coursera = [
    dict(
        name="Palo Alto Networks Cybersecurity", issuer="Palo Alto Networks", kind="Specialization",
        completed="Apr 30, 2024", accent="#e8452c", tile=["Palo Alto", "Networks"], tile_fs="0.64rem",
        skills=["Networking", "Network Security", "Cloud Security", "Security Operations"],
        url="https://www.coursera.org/account/accomplishments/specialization/B9X7ZDAYNH6B",
    ),
    dict(
        name="Salesforce Sales Operations", issuer="Salesforce & Pathstream", kind="Specialization",
        completed="May 2, 2024", accent="#0b827c", tile=["Salesforce"], tile_fs="0.66rem",
        skills=["Dashboard", "Campaign Management", "Data Management", "Sales Operations", "Order Management",
                "CRM Software", "Data Visualization", "Customer Success"],
        url="https://www.coursera.org/account/accomplishments/specialization/VYTX6E3RTRMN",
    ),
    dict(
        name="IBM IT Support", issuer="IBM", kind="Professional Certificate",
        completed="May 9, 2024", accent="#1f70c1", tile=["IBM"], tile_fs="1.3rem",
        skills=["IT Service Management", "Cloud Computing", "Cybersecurity Essentials", "Computer Networking",
                "Technical Support", "Customer Service", "Databases", "Encryption"],
        url="https://www.coursera.org/account/accomplishments/specialization/certificate/ZDY73VEKBSSD",
    ),
]

microsoft = [
    dict(
        name="Microsoft Certified: Azure AI Fundamentals", issuer="Microsoft",
        earned="May 31, 2026", credential_id="53BDCE0C01AA935C", cert_number="44BEBB-D347C5", tile_label="Azure AI",
        skills=["Identify AI concepts and capabilities", "Implement AI solutions with Microsoft Foundry"],
        url="https://learn.microsoft.com/en-us/users/tifealli-3680/credentials/53bdce0c01aa935c",
    ),
    dict(
        name="Microsoft Certified: Azure Fundamentals", issuer="Microsoft",
        earned="Apr 30, 2026", credential_id="FFD9841D04767793", cert_number="AA7AC6-101SA8", tile_label="Azure",
        skills=["Describe cloud concepts", "Describe Azure architecture and services",
                "Describe Azure management and governance"],
        url="https://learn.microsoft.com/en-us/users/tifealli-0341/credentials/ffd9841d04767793",
    ),
]

_SLUGS = {
    "CompTIA Security+ ce Certification": "comptia-security-plus",
    "CCNA": "ccna",
    "CompTIA IT Operations Specialist – CIOS Stackable Certification": "comptia-cios",
    "CompTIA Network+ ce Certification": "comptia-network-plus",
    "Linux Essentials Certificate": "linux-essentials",
    "AWS Certified Solutions Architect – Associate": "aws-solutions-architect-associate",
    "AWS Certified Cloud Practitioner": "aws-cloud-practitioner",
    "Palo Alto Networks Cybersecurity": "palo-alto-cybersecurity",
    "Salesforce Sales Operations": "salesforce-sales-operations",
    "IBM IT Support": "ibm-it-support",
    "Microsoft Certified: Azure AI Fundamentals": "azure-ai-fundamentals",
    "Microsoft Certified: Azure Fundamentals": "azure-fundamentals",
}
_PATHS = {
    "comptia-security-plus": "badges/c17757f0-de65-4e8b-90ad-90f3bc7122c9/",
    "ccna": "badges/d69ec60f-34b2-4279-98a0-7901488d6a1f/",
    "comptia-cios": "badges/b17fbb88-8fd3-449c-8e00-ff5bef9c12e4/",
    "comptia-network-plus": "badges/0a9dc3c9-1490-4317-a404-64ea30a71471/",
    "linux-essentials": "badges/aff8c88c-c5d7-453b-9448-7424c5f31198/",
    "aws-solutions-architect-associate": "badges/b874e8f3-8d4b-451c-9bd1-812c6f0f144a/",
    "aws-cloud-practitioner": "badges/07a53cae-652f-4533-8d5e-a81d5046a578/",
    "palo-alto-cybersecurity": "account/accomplishments/specialization/B9X7ZDAYNH6B/",
    "salesforce-sales-operations": "account/accomplishments/specialization/VYTX6E3RTRMN/",
    "ibm-it-support": "account/accomplishments/specialization/certificate/ZDY73VEKBSSD/",
    "azure-ai-fundamentals": "en-us/users/tifealli-3680/credentials/53bdce0c01aa935c/",
    "azure-fundamentals": "en-us/users/tifealli-0341/credentials/ffd9841d04767793/",
}
for _item in credly + coursera + microsoft:
    _item["slug"] = _SLUGS[_item["name"]]
    _item["path"] = _PATHS[_item["slug"]]

e = html.escape


def chips(skills, max_n=6):
    shown = skills[:max_n]
    out = "".join(f'<span class="chip">{e(s)}</span>' for s in shown)
    if len(skills) > max_n:
        out += f'<span class="chip chip-more">+{len(skills) - max_n}</span>'
    return out


def credly_card(b):
    expiry = f"Expires {e(b['expires'])}" if b["expires"] else "No expiration"
    return f"""      <article class="card" data-cat="industry">
        <div class="card-top">
          <div class="badge-frame"><img src="{e(b['image'])}" alt="{e(b['name'])} badge"></div>
          <div class="card-heading">
            <span class="issuer">{e(b['issuer'])}</span>
            <h3>{e(b['name'])}</h3>
            <p class="dates dates-stack"><span>Issued {e(b['issued'])}</span><span>{expiry}</span></p>
          </div>
        </div>
        <div class="skills">{chips(b['skills'])}</div>
        <div class="card-foot">
          <span class="status"><span class="pulse"></span>Active</span>
          <a class="verify" href="{e(b['path'])}">Open credential page &#8599;</a>
        </div>
      </article>"""


def coursera_card(c):
    lines = "".join(f"<span>{e(t)}</span>" for t in c["tile"])
    return f"""      <article class="card" data-cat="coursera">
        <div class="card-top">
          <div class="issuer-tile" style="--tile:{c['accent']};font-size:{c['tile_fs']}">{lines}</div>
          <div class="card-heading">
            <span class="issuer">{e(c['issuer'])}</span>
            <h3>{e(c['name'])}</h3>
            <p class="dates dates-stack"><span>{e(c['kind'])}</span><span>Completed {e(c['completed'])}</span></p>
          </div>
        </div>
        <div class="skills">{chips(c['skills'])}</div>
        <div class="card-foot">
          <span class="status status-coursera">Completed</span>
          <a class="verify" href="{e(c['path'])}">Open credential page &#8599;</a>
        </div>
      </article>"""


def microsoft_card(m):
    return f"""      <article class="card" data-cat="microsoft">
        <div class="card-top">
          <div class="issuer-tile tile-ms">
            <span class="ms-grid"><i></i><i></i><i></i><i></i></span>
            <span class="ms-label">{e(m['tile_label'])}</span>
          </div>
          <div class="card-heading">
            <span class="issuer">Microsoft</span>
            <h3>{e(m['name'])}</h3>
            <p class="dates dates-stack"><span>Earned {e(m['earned'])}</span><span>Credential ID {e(m['credential_id'])}</span></p>
          </div>
        </div>
        <div class="skills">{chips(m['skills'], max_n=8)}</div>
        <div class="card-foot">
          <span class="status"><span class="pulse"></span>Active</span>
          <a class="verify" href="{e(m['path'])}">Open credential page &#8599;</a>
        </div>
      </article>"""


total = len(credly) + len(coursera) + len(microsoft)

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Anu Alli — Credentials &amp; Certifications</title>
<meta name="description" content="Verified credential record for Anu Alli: {total} certifications and specializations across cybersecurity, cloud, and networking.">
<style>
  :root {{
    --paper:#f5f2ea; --card:#ffffff; --ink:#14181f; --muted:#5a6573; --line:#e4dfd3;
    --accent:#0f4c3a; --accent-soft:#e7f0ea; --gold:#a67c2e;
    --radius:18px; font-size:16px;
  }}
  * {{ box-sizing:border-box; }}
  html {{ scroll-behavior:smooth; }}
  body {{
    margin:0; background:var(--paper); color:var(--ink);
    font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
    -webkit-font-smoothing:antialiased; line-height:1.45;
    background-image:radial-gradient(circle at 12% 0%,rgba(15,76,58,.07),transparent 42%),
                     radial-gradient(circle at 88% 12%,rgba(166,124,46,.08),transparent 38%);
  }}
  a {{ color:inherit; }}
  .wrap {{ max-width:1120px; margin:0 auto; padding:28px 24px 72px; }}

  header.top {{ display:flex; align-items:center; justify-content:space-between; gap:16px; padding:6px 2px 22px; }}
  .brand {{ display:flex; align-items:center; gap:12px; font-weight:650; letter-spacing:-.01em; }}
  .monogram {{ width:42px; height:42px; border-radius:12px; display:grid; place-items:center; background:var(--ink); color:#f7f3e8; font-weight:700; font-size:.95rem; letter-spacing:.02em; }}
  .brand small {{ display:block; font-weight:500; color:var(--muted); font-size:.78rem; letter-spacing:.02em; }}
  .top-meta {{ color:var(--muted); font-size:.8rem; text-align:right; }}

  .hero {{ background:linear-gradient(150deg,#12211c 0%,#0f4c3a 58%,#1d6b51 100%); color:#eff5ef; border-radius:28px; padding:44px 44px 38px; position:relative; overflow:hidden; }}
  .hero::after {{ content:""; position:absolute; right:-90px; top:-120px; width:360px; height:360px; border-radius:50%; border:1px solid rgba(255,255,255,.14); box-shadow:0 0 0 42px rgba(255,255,255,.04), 0 0 0 96px rgba(255,255,255,.03); }}
  .eyebrow {{ display:inline-flex; align-items:center; gap:8px; text-transform:uppercase; letter-spacing:.16em; font-size:.7rem; font-weight:650; color:#c9e8d6; }}
  .eyebrow::before {{ content:""; width:22px; height:1px; background:#8fd0ad; display:inline-block; }}
  .hero h1 {{ font-size:clamp(2.5rem,6vw,4rem); line-height:1.02; letter-spacing:-.035em; margin:14px 0 10px; font-weight:700; }}
  .hero p.tag {{ margin:0; color:#d5e7da; font-size:1.05rem; max-width:560px; }}
  .stats {{ display:flex; flex-wrap:wrap; gap:12px; margin-top:28px; max-width:620px; }}
  .stat {{ flex:1 1 0; min-width:118px; background:rgba(255,255,255,.08); border:1px solid rgba(255,255,255,.14); border-radius:14px; padding:12px 16px; }}
  .stat b {{ display:block; font-size:1.55rem; letter-spacing:-.02em; line-height:1.1; }}
  .stat span {{ font-size:.74rem; color:#c2dccd; text-transform:uppercase; letter-spacing:.08em; }}
  .hero-note {{ margin-top:24px; font-size:.8rem; color:#b8d5c3; max-width:640px; }}

  .toolbar {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:14px; margin:34px 0 20px; }}
  .filters {{ display:flex; flex-wrap:wrap; gap:8px; }}
  .filter {{ appearance:none; border:1px solid var(--line); background:#fbfaf5; color:var(--ink); padding:9px 16px; border-radius:999px; font:inherit; font-size:.84rem; font-weight:600; cursor:pointer; transition:all .15s ease; letter-spacing:-.005em; }}
  .filter:hover {{ border-color:#c9c2b2; }}
  .filter.active {{ background:var(--ink); color:#fbf8ef; border-color:var(--ink); }}
  .filter .n {{ opacity:.55; font-weight:500; margin-left:4px; }}
  .toolbar .count {{ color:var(--muted); font-size:.82rem; }}

  .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(315px,1fr)); gap:16px; }}
  .card {{ background:var(--card); border:1px solid var(--line); border-radius:var(--radius); padding:20px 20px 16px; display:flex; flex-direction:column; gap:14px; box-shadow:0 1px 0 rgba(20,24,31,.03), 0 12px 28px -22px rgba(20,24,31,.35); transition:transform .18s ease, box-shadow .18s ease, border-color .18s ease; }}
  .card:hover {{ transform:translateY(-2px); border-color:#d3ccbb; box-shadow:0 1px 0 rgba(20,24,31,.03), 0 20px 36px -22px rgba(20,24,31,.45); }}
  .card.hidden {{ display:none; }}
  .card-top {{ display:flex; gap:14px; align-items:flex-start; }}
  .badge-frame {{ flex:0 0 86px; width:86px; height:86px; border-radius:14px; background:#fff; border:1px solid var(--line); display:grid; place-items:center; overflow:hidden; }}
  .badge-frame img {{ width:100%; height:100%; object-fit:contain; display:block; }}
  .issuer-tile {{ flex:0 0 86px; width:86px; height:86px; border-radius:14px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:2px; text-align:center; background:var(--tile,#1f70c1); color:#fff; font-weight:700; letter-spacing:.02em; line-height:1.08; text-transform:uppercase; box-shadow:inset 0 0 0 1px rgba(0,0,0,.08); padding:6px; }}
  .tile-ms {{ background:#0f6cbd; }}
  .ms-grid {{ display:grid; grid-template-columns:13px 13px; grid-template-rows:13px 13px; gap:3px; }}
  .ms-grid i {{ background:#fff; display:block; border-radius:2px; }}
  .ms-label {{ font-size:.56rem; font-weight:600; letter-spacing:.08em; text-transform:uppercase; opacity:.92; }}
  .card-heading {{ min-width:0; }}
  .issuer {{ display:inline-block; font-size:.67rem; font-weight:700; text-transform:uppercase; letter-spacing:.09em; color:var(--accent); background:var(--accent-soft); padding:3px 8px; border-radius:6px; margin-bottom:8px; }}
  .card h3 {{ margin:0 0 6px; font-size:1.02rem; line-height:1.28; letter-spacing:-.015em; }}
  .dates {{ margin:0; color:var(--muted); font-size:.78rem; display:flex; flex-wrap:wrap; gap:5px; }}
  .dates .dot {{ opacity:.5; }}
  .dates-stack {{ flex-direction:column; gap:1px; }}

  .skills {{ display:flex; flex-wrap:wrap; gap:6px; }}
  .chip {{ font-size:.71rem; color:#3b4350; background:#f4f1e8; border:1px solid #ebe6d9; padding:4px 9px; border-radius:999px; white-space:normal; line-height:1.3; max-width:100%; overflow-wrap:anywhere; }}
  .chip-more {{ background:transparent; border-style:dashed; color:var(--muted); }}
  .card-foot {{ display:flex; align-items:center; justify-content:space-between; gap:10px; padding-top:12px; margin-top:auto; border-top:1px solid var(--line); }}
  .status {{ display:inline-flex; align-items:center; gap:7px; font-size:.74rem; color:#0f4c3a; font-weight:650; }}
  .pulse {{ width:7px; height:7px; border-radius:50%; background:#22a06b; box-shadow:0 0 0 3px rgba(34,160,107,.16); }}
  .status-coursera {{ color:#6b5a2a; }}
  .status-coursera::before {{ content:""; width:7px; height:7px; border-radius:50%; background:#c9a23d; display:inline-block; }}
  .verify {{ font-size:.77rem; font-weight:650; text-decoration:none; color:var(--ink); border-bottom:1px solid transparent; }}
  .verify:hover {{ border-bottom-color:var(--ink); }}

  footer {{ margin-top:42px; border-top:1px solid var(--line); padding-top:18px; color:#4b5563; font-size:.8rem; display:flex; flex-wrap:wrap; gap:8px 24px; justify-content:space-between; }}
  footer p {{ margin:0; max-width:720px; }}

  @media (max-width:640px) {{
    .wrap {{ padding:18px 14px 56px; }}
    .hero {{ padding:30px 24px 26px; border-radius:22px; }}
    .badge-frame, .issuer-tile {{ flex-basis:72px; width:72px; height:72px; }}
    .toolbar .count {{ display:none; }}
  }}
  @media print {{
    body {{ background:#fff; }}
    .toolbar, .hero::after {{ display:none; }}
    .card {{ break-inside:avoid; box-shadow:none; }}
  }}
</style>
</head>
<body>
<div class="wrap">

  <header class="top">
    <div class="brand">
      <div class="monogram">AA</div>
      <div>Anu Alli<small>Credential record</small></div>
    </div>
    <div class="top-meta">Updated Dec 26, 2026</div>
  </header>

  <section class="hero">
    <span class="eyebrow">Verified credentials</span>
    <h1>Anu Alli</h1>
    <p class="tag">Cybersecurity, cloud, and network engineering credentials — certifications and specializations earned across leading industry programs.</p>
    <div class="stats">
      <div class="stat"><b>{total}</b><span>Credentials</span></div>
      <div class="stat"><b>8</b><span>Issuers</span></div>
      <div class="stat"><b>{len(credly) + len(microsoft)}</b><span>Active certifications</span></div>
    </div>
    <p class="hero-note">Each credential below has its own page mirroring the public issuing record. Open any card to view that credential.</p>
  </section>

  <div class="toolbar">
    <div class="filters" role="tablist" aria-label="Credential categories">
      <button class="filter active" data-filter="all">All<span class="n">{total}</span></button>
      <button class="filter" data-filter="industry">Industry certifications<span class="n">{len(credly)}</span></button>
      <button class="filter" data-filter="coursera">Specializations<span class="n">{len(coursera)}</span></button>
      <button class="filter" data-filter="microsoft">Microsoft<span class="n">{len(microsoft)}</span></button>
    </div>
    <div class="count" id="count">Showing {total} of {total}</div>
  </div>

  <main class="grid" id="grid">
{chr(10).join(credly_card(b) for b in credly)}
{chr(10).join(coursera_card(c) for c in coursera)}
{chr(10).join(microsoft_card(m) for m in microsoft)}
  </main>

  <footer>
    <p>This page is a consolidated record of credentials earned by Anu Alli. Each credential page is duplicated from the issuing organization’s public credential record.</p>
    <p>CompTIA · Cisco · AWS · LPI · Palo Alto Networks · Salesforce &amp; Pathstream · IBM · Microsoft</p>
  </footer>
</div>

<script>
  const buttons = document.querySelectorAll('.filter');
  const cards = document.querySelectorAll('.card');
  const countEl = document.getElementById('count');
  const total = cards.length;
  buttons.forEach(btn => btn.addEventListener('click', () => {{
    buttons.forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const f = btn.dataset.filter;
    let shown = 0;
    cards.forEach(c => {{
      const ok = f === 'all' || c.dataset.cat === f;
      c.classList.toggle('hidden', !ok);
      if (ok) shown++;
    }});
    countEl.textContent = 'Showing ' + shown + ' of ' + total;
  }}));
</script>
</body>
</html>
"""

with open(OUT, "w", encoding="utf-8") as f:
    f.write(page)
print("wrote", OUT, len(page), "bytes")
