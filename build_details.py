#!/usr/bin/env python3
"""Generate per-credential detail pages for Anu Alli that closely mimic
the source platform pages (Credly / Coursera / Microsoft Learn)."""
import html
import importlib.util
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE, "certs")
os.makedirs(OUT_DIR, exist_ok=True)

spec = importlib.util.spec_from_file_location("cred_build", os.path.join(BASE, "build.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

credly, coursera, microsoft = mod.credly, mod.coursera, mod.microsoft
OCC = json.load(open(os.path.join(BASE, "occupations.json"), encoding="utf-8"))

e = html.escape

MONTHS = {"Jan": "January", "Feb": "February", "Mar": "March", "Apr": "April", "May": "May",
          "Jun": "June", "Jul": "July", "Aug": "August", "Sep": "September", "Oct": "October",
          "Nov": "November", "Dec": "December"}


def full_date(s):
    if not s:
        return s
    for abbr, full in MONTHS.items():
        if s.startswith(abbr + " "):
            return full + s[len(abbr):]
    return s


# ---------------------------------------------------------------- shared chrome
TOPBAR_CSS = """
  * { box-sizing:border-box; }
  html { scroll-behavior:smooth; }
  a { color:inherit; }
  .topbar { display:flex; justify-content:space-between; align-items:center; gap:12px; padding:8px 20px; background:#f7f7f8; border-bottom:1px solid #ececec; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif; font-size:12px; color:#666; }
  .topbar a { color:#333; text-decoration:none; font-weight:600; }
  .topbar a:hover { text-decoration:underline; }
"""
def topbar(prefix):
    return f'<div class="topbar"><a href="{prefix}index.html">&#8592; Anu Alli · All credentials</a><span>Credential record</span></div>'

def prefix_for(path):
    return "../" * (path.strip("/").count("/") + 1)
DISCLAIMER = ('Duplicated credential record for Anu Alli — mirrored from the issuing organization’s public '
              'credential record. All credential names and marks belong to their respective owners.')

# ================================================================ CREDLY
CREDLY_EXTRA = {
    "comptia-security-plus": dict(
        criteria_label="Earning Criteria",
        criteria=[
            "Obtain the recommended experience -- CompTIA Network+ and two years of experience in IT administration with a security focus.",
            "Achieve a passing score on the CompTIA Security+ performance-based exam.",
            "Complete continuing education requirements for renewal.",
        ],
        standards="Accredited by ANSI to show compliance with the ISO 17024 Standard",
        evidence=("Criteria", "SY0-701 - CompTIA Security+ certification exam"),
        skills=["Access Control", "CompTIA", "Cryptography", "Cyber Forensics", "Data Security",
                "Disaster Recovery Planning", "Firewall Configuration", "Information Security Management",
                "Malware Identification", "Mobile Device Security", "Network Security", "Security Awareness",
                "Security Configuration", "Security Management", "Security Policies", "Threat Detection",
                "Threat Management"],
        description="Earners of the CompTIA Security+ certification have the knowledge and skills necessary to perform core security functions required of any cybersecurity role. CompTIA Security+ professionals know how to identify and address potential threats, attacks and vulnerabilities and they have established techniques in risk management, risk mitigation, threat management and intrusion detection.",
    ),
    "ccna": dict(
        criteria_label="Certification Criteria",
        criteria=["Pass the 120-minute proctored Cisco Certified Network Associate exam (CCNA 200-301) which maps to the CCNA certification."],
        standards="Institute for Credentialing Excellence · ANSI National Accreditation Board (ISO/IEC 17024)",
        evidence=None,
        skills=["Access Connectivity", "Architectures and Services", "Assurance and Automation", "Automation",
                "Connectivity", "Core Routing", "High Availability and Fast Convergence", "IP", "IP services",
                "Network Access", "Network Fundamentals", "Programmability", "Security", "Security Fundamentals"],
        description="Earners of Cisco CCNA - Implementing and Administering Cisco Solutions (CCNA) have demonstrated knowledge and skills related to network fundamentals, network access, IP connectivity, IP services, security fundamentals, and automation and programmability.",
    ),
    "comptia-cios": dict(
        criteria_label="Earning Criteria",
        criteria=["CompTIA A+ ce Certification", "CompTIA Network+ ce Certification"],
        standards=None,
        evidence=None,
        skills=["Cloud Networking", "Hardware Configuration", "Hardware Troubleshooting", "Help Desk", "Linux",
                "Mac Support", "Mobile Device Support", "Network Management", "Network Security", "Operating Systems",
                "Routing and Switching", "Software Defined Networking", "Software Troubleshooting",
                "System Backup and Recovery", "Systems Administration", "Technical Support", "Virtualization"],
        description="Earners of the CompTIA IT Operations Specialist (CIOS) certification have the ability to manage the flow of a workplace and optimize day-to-day activities. These IT operations specialists have demonstrated the ability to analyze business operations and identify customer needs.",
    ),
    "comptia-network-plus": dict(
        criteria_label="Earning Criteria",
        criteria=[
            "Obtain the recommended experience -- CompTIA A+ and a minimum of 9-12 months of professional networking experience",
            "Achieve a passing score on the CompTIA Network+ performance-based exam",
            "Complete continuing education requirements for renewal",
        ],
        standards="Accredited by ANSI to show compliance with the ISO 17024 Standard",
        evidence=("Criteria", "CompTIA Network+ ce"),
        skills=["BCDR", "Cloud Networking", "CompTIA", "CompTIA Network+", "DHCP", "Domain Name System (DNS)",
                "Infrastructure as Code (IaC)", "Network Management", "Network Security", "Network Troubleshooting",
                "Routing and Switching", "Software Defined Networking", "System/Network Configuration",
                "Virtual Private Networking (VPN)", "Virtualization", "Vulnerability Management",
                "Wide Area Network (WAN)", "Wireless Networks", "Wireless Technologies"],
        description="Earners of the CompTIA Network+ certification have the skills needed to troubleshoot, configure, and manage wired and wireless networks found in companies around the world. CompTIA Network+ professionals have demonstrated the ability to design and implement functional networks, configure, manage, and maintain essential network devices, implement network security, and troubleshoot network problems.",
    ),
    "linux-essentials": dict(
        criteria_label="Certification Criteria",
        criteria=["Passing the Linux Essentials 010 exam. The Linux Essentials exam contains 40 questions and must be completed within 60-minutes."],
        standards=None,
        evidence=None,
        skills=["Bash", "Command Line", "DNS Client Configuration", "File Permissions", "Linux",
                "Linux File Permissions", "Linux User Management", "Open Source Software", "Security", "Shell Scripting"],
        description="The earner of this badge has demonstrated they have an understanding of the Linux and open source industry; have knowledge of the most popular open source applications; understand the major components of the Linux operating system; have the technical proficiency to work on the Linux command line; and have a basic understanding of security and administration.",
    ),
    "aws-solutions-architect-associate": dict(
        criteria_label="Certification Criteria",
        criteria=["Successfully passed the AWS Certified Solutions Architect – Associate exam."],
        standards=None,
        evidence=None,
        skills=["AWS", "AWS Certification", "AWS Cloud", "Amazon Web Services", "Cloud Architecture",
                "Cloud Certification", "Cloud Data", "Cloud Infrastructure", "Cloud Services"],
        description="Earners of this certification have a comprehensive understanding of AWS services and technologies. They demonstrated the ability to build secure and robust solutions using architectural design principles based on customer requirements. Badge owners are able to strategically design well-architected distributed systems that are scalable, resilient, efficient, and fault-tolerant.",
    ),
    "aws-cloud-practitioner": dict(
        criteria_label="Certification Criteria",
        criteria=["Successfully passed the AWS Certified Cloud Practitioner exam."],
        standards=None,
        evidence=None,
        skills=["AWS", "AWS Certification", "AWS Cloud", "Amazon Web Services", "Cloud Certification",
                "Cloud Computing", "Cloud Platform", "Cloud Services"],
        description="Earners of this certification have a fundamental understanding of IT services and their uses in the AWS Cloud. They demonstrated cloud fluency and foundational AWS knowledge. Badge owners are able to identify essential AWS services necessary to set up AWS-focused projects.",
    ),
}

CREDLY_CSS = TOPBAR_CSS + """
  body { margin:0; background:#fff; color:#2e2e2e; font-family:"Open Sans","Segoe UI",Arial,sans-serif; font-size:15px; line-height:1.5; }
  .c-nav { display:flex; align-items:center; gap:22px; padding:18px 40px; border-bottom:1px solid #e8e8e8; background:#fff; }
  .c-logo img { height:38px; display:block; }
  .c-search { flex:1; max-width:520px; display:flex; align-items:center; gap:10px; border:1px solid #c9c9c9; border-radius:6px; padding:10px 12px; color:#777; font-size:13px; }
  .c-nav-right { margin-left:auto; display:flex; gap:10px; align-items:center; }
  .btn-outline { border:1px solid #005850; color:#005850; border-radius:8px; padding:9px 16px; font-size:13.5px; font-weight:600; background:#fff; white-space:nowrap; }
  .btn-solid { border:1px solid #005850; background:#005850; color:#fff; border-radius:8px; padding:9px 16px; font-size:13.5px; font-weight:600; white-space:nowrap; }
  .earner-strip { border-bottom:1px solid #e8e8e8; padding:14px 24px; display:flex; align-items:center; justify-content:space-between; gap:16px; }
  .earner-left { display:flex; align-items:center; gap:12px; }
  .avatar { width:52px; height:52px; border-radius:50%; background:#dbe4ef; color:#33465c; display:grid; place-items:center; font-weight:700; font-size:15px; }
  .issued-line { font-size:13.5px; color:#444; }
  .issued-line a { color:#005850; font-weight:600; text-decoration:underline; }
  .date-line { font-size:13px; color:#666; }
  .earner-actions { display:flex; align-items:center; gap:18px; }
  .verify-link { color:#005850; font-weight:700; font-size:13.5px; display:inline-flex; gap:6px; align-items:center; }
  .celebrate { border:1px solid #005850; color:#005850; border-radius:8px; padding:8px 14px; font-size:13px; font-weight:600; display:inline-flex; gap:6px; align-items:center; }
  .container { max-width:1180px; margin:0 auto; padding:44px 34px 60px; }
  .hero { display:grid; grid-template-columns:340px minmax(0,1fr); gap:40px; align-items:flex-start; }
  .badge-art { width:340px; height:340px; }
  .badge-art img { width:100%; height:100%; object-fit:contain; display:block; }
  h1 { font-family:Georgia,"Times New Roman",serif; font-size:32px; font-weight:700; color:#2e2e2e; line-height:1.2; margin:0 0 8px; letter-spacing:-.01em; }
  .issuer { font-size:13.5px; color:#5c5c5c; margin:0 0 16px; }
  .issuer a { color:#005850; text-decoration:underline; }
  .desc { color:#4a4a4a; font-size:14.5px; line-height:1.62; margin:0 0 10px; }
  .learn { color:#005850; font-size:14px; text-decoration:underline; }
  h3 { font-size:15.5px; font-weight:700; margin:26px 0 8px; color:#2e2e2e; }
  ul.criteria { margin:0; padding-left:20px; color:#4a4a4a; font-size:14.5px; }
  ul.criteria li { margin:5px 0; }
  .chips { display:flex; flex-wrap:wrap; gap:8px; }
  .chip { border:1px solid #b9cfc9; border-radius:4px; padding:6px 12px; font-size:12.5px; color:#2e2e2e; background:#fff; }
  .std span { color:#005850; text-decoration:underline; font-size:14px; }
  .evidence .k { font-weight:700; font-size:13px; margin:8px 0 2px; }
  .evidence .v { font-size:13.5px; color:#4a4a4a; }
  .section-title { text-align:center; font-family:Georgia,serif; font-size:23px; font-weight:700; color:#2e2e2e; margin:56px 0 0; }
  .section-title::after { content:""; display:block; width:56px; height:2px; background:#2e2e2e; margin:10px auto 0; }
  .occ-card { border:1px solid #e2e2e2; border-radius:6px; padding:22px 24px; display:flex; gap:24px; justify-content:space-between; align-items:center; margin-top:16px; }
  .occ-card h4 { margin:0 0 6px; font-size:16px; font-family:Georgia,serif; }
  .occ-card p { margin:0; font-size:13.5px; color:#555; line-height:1.55; }
  .related { display:grid; grid-template-columns:repeat(3,1fr); gap:8px; margin-top:18px; }
  .rel-card { display:flex; gap:12px; align-items:center; text-decoration:none; padding:10px 12px; border-right:1px solid #eee; }
  .rel-card:last-child { border-right:0; }
  .rel-card img { width:52px; height:52px; object-fit:contain; }
  .rel-card span { font-size:12.5px; font-weight:600; line-height:1.3; }
  .rel-card:hover span { text-decoration:underline; }
  .site-foot { border-top:1px solid #e8e8e8; padding:22px 24px 30px; text-align:center; font-size:12px; color:#8a8a8a; }
  .site-foot .links { display:flex; flex-wrap:wrap; gap:18px; justify-content:center; margin-bottom:12px; }
  @media (max-width:820px) {
    .c-nav { padding:14px 16px; flex-wrap:wrap; gap:10px; }
    .c-search { display:none; }
    .earner-strip { flex-wrap:wrap; padding:12px 16px; }
    .container { padding:26px 16px 44px; }
    .hero { grid-template-columns:1fr; gap:18px; }
    .badge-art { width:220px; height:220px; margin:0 auto; }
    .occ-card { flex-direction:column; align-items:flex-start; }
    .related { grid-template-columns:1fr; }
    .rel-card { border-right:0; border-bottom:1px solid #eee; }
  }
"""


def credly_page(b):
    x = CREDLY_EXTRA[b["slug"]]
    prefix = prefix_for(b["path"])
    img = prefix + b["image"]
    expiry = full_date(b["expires"]) if b["expires"] else "No expiration"
    criteria = "".join(f"<li>{e(c)}</li>" for c in x["criteria"])
    skills = "".join(f'<span class="chip">{e(s)}</span>' for s in x["skills"])
    standards = (f'<h3>Standards</h3><div class="std"><span>{e(x["standards"])}</span></div>'
                 if x.get("standards") else "")
    evidence = ""
    if x.get("evidence"):
        k, v = x["evidence"]
        evidence = f'<h3>Evidence</h3><div class="evidence"><div class="k">{e(k)}</div><div class="v">{e(v)}</div></div>'

    occ = OCC.get(b["name"], [])
    occ_html = ""
    if occ:
        cards = "".join(
            f'<div class="occ-card"><div><h4>{e(o["role"])}</h4><p>{e(o["desc"])}</p></div>'
            f'<span class="btn-outline">Learn More</span></div>' for o in occ)
        occ_html = f'<section><h2 class="section-title">Occupations</h2>{cards}</section>'

    others = [o for o in credly if o["slug"] != b["slug"]][:3]
    related_cards = "".join(
        f'<a class="rel-card" href="../{e(o["path"].strip("/").split("/")[-1])}/"><img src="{prefix}{e(o["image"])}" alt="">'
        f'<span>{e(o["name"])}</span></a>' for o in others)
    related_html = f'<section><h2 class="section-title">Related</h2><div class="related">{related_cards}</div></section>'

    body = f"""{topbar(prefix)}
<header class="c-nav">
  <a class="c-logo" href="{prefix}index.html"><img src="{prefix}assets/credly-logo.svg" alt="Credly"></a>
  <div class="c-search"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#777" stroke-width="2"><circle cx="11" cy="11" r="7"/><line x1="16.5" y1="16.5" x2="21" y2="21"/></svg><span>Search by badge name, organization, skill, occupation or learning pathway</span></div>
  <div class="c-nav-right"><span class="btn-outline">Create Account</span><span class="btn-solid">Sign In</span></div>
</header>
<div class="earner-strip">
  <div class="earner-left">
    <div class="avatar">AA</div>
    <div>
      <div class="issued-line">This badge was issued to <a href="{prefix}index.html">Anu Alli</a></div>
      <div class="date-line">Date issued: {e(full_date(b['issued']))} &nbsp;|&nbsp; Expires: {e(expiry)}</div>
    </div>
  </div>
  <div class="earner-actions">
    <span class="verify-link"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#005850" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.6 2.6L16 9.7"/></svg>Verify</span>
    <span class="celebrate"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#005850" stroke-width="1.8"><path d="M4 20l4.5-11 6.5 6.5L4 20z"/><path d="M14 6l1-2M18 9l2-1M15.5 10.5L17 12"/></svg>Celebrate</span>
  </div>
</div>
<main class="container">
  <section class="hero">
    <div class="badge-art"><img src="{e(img)}" alt="{e(b['name'])} badge"></div>
    <div class="hero-copy">
      <h1>{e(b['name'])}</h1>
      <p class="issuer">Issued by <a href="{prefix}index.html">{e(b['issuer'])}</a></p>
      <p class="desc">{e(x['description'])}</p>
      <span class="learn">Learn more</span>
      <h3>{e(x['criteria_label'])}</h3>
      <ul class="criteria">{criteria}</ul>
      <h3>Skills</h3>
      <div class="chips">{skills}</div>
      {standards}
      {evidence}
    </div>
  </section>
  {occ_html}
  {related_html}
</main>
<footer class="site-foot">
  <div class="links"><span>Credly</span><span>About Credly</span><span>Terms</span><span>Privacy</span><span>Support</span></div>
  <div>{e(DISCLAIMER)}</div>
</footer>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(b['name'])} - Credly</title>
<meta name="robots" content="noindex">
<style>{CREDLY_CSS}</style>
</head>
<body>
{body}
</body>
</html>"""


# ================================================================ COURSERA
COURSERA_EXTRA = {
    "palo-alto-cybersecurity": dict(
        cert_date="Apr 30, 2024",
        courses=[
            "Palo Alto Networks Cybersecurity Foundation",
            "Palo Alto Networks Network Security Fundamentals",
            "Palo Alto Networks Cloud Security Fundamentals",
            "Palo Alto Networks Security Operations Fundamentals",
        ],
        cert_desc="The Palo Alto Networks Cybersecurity Professional Certificate prepares students for entry level careers in cybersecurity, with an emphasis on learning the fundamentals of Networking, Network Security, Cloud Security, and Security Operations related to Palo Alto Networks Technology and the cybersecurity industry as a whole. The Cybersecurity Specialization along with access to additional resources can be used to prepare for the Palo Alto Networks Cybersecurity Apprentice examination from Pearson Vue.",
        signers=[("James Dalton", "James Dalton, Palo Alto Networks Cybersecurity Academy")],
        verify="https://coursera.org/verify/professional-cert/B9X7ZDAYNH6B",
        blurb="The Palo Alto Networks Cybersecurity Specialization prepares students for entry-level cybersecurity careers, with an emphasis on the fundamentals of networking, network security, cloud security, and security operations related to Palo Alto Networks technology.",
        skills=["Networking", "Network Security", "Cloud Security", "Security Operations"],
    ),
    "salesforce-sales-operations": dict(
        cert_date="May 3, 2024",
        courses=[
            "Sales and CRM Overview",
            "Lead Management in Salesforce",
            "Opportunity Management in Salesforce",
            "Reports, Dashboards, and Customer Success in Salesforce",
        ],
        cert_desc="In this Specialization, learners mastered the foundational skills in Salesforce needed to start a new career. Specifically, learners gained an overview of Sales and CRM fundamentals, managed leads in Salesforce, managed opportunities in Salesforce, effectively leveraged Salesforce data with reports and dashboards in the Sales Cloud, and optimized customer success in the Service Cloud.",
        signers=[("Anthony Jones", "Anthony Jones, M.S.Ed."), ("Angela Prakash", "Angela Prakash")],
        verify="https://coursera.org/verify/professional-cert/VYTX6E3RTRMN",
        blurb="Build reports, charts and dashboards in Salesforce to communicate relevant information about sales performance to stakeholders and executives, and use Salesforce Sales Cloud Lightning to manage accounts, opportunities, products, quotes, and contracts.",
        skills=["Dashboard", "Campaign Management", "Data Management", "Sales Support", "Sales Operations",
                "Order Management", "Closing (Sales)", "CRM Software", "Customer and Client Support",
                "Sales Process", "Order Entry", "Data Visualization"],
    ),
    "ibm-it-support": dict(
        cert_date="May 9, 2024",
        courses=[
            "Introduction to Technical Support",
            "Introduction to Hardware and Operating Systems",
            "Introduction to Software, Programming, and Databases",
            "Introduction to Networking and Storage",
            "Introduction to Cybersecurity Essentials",
            "Introduction to Cloud Computing",
            "Practice Exam for CompTIA Tech+ Certification",
            "Technical Support (IT) Case Studies and Capstone",
            "Tech Support Career Guide and Interview Preparation",
        ],
        cert_desc="Those who earn the IBM Technical Support Professional Certificate have completed 9 courses developed by IBM that include hands-on, practice-based assessments and are designed to prepare learners for entry-level roles in the field. Learners have a strong foundation in IT fundamentals, setup and configuration of hardware and software, programming basics, database fundamentals, cloud computing concepts, networking and cybersecurity essentials. They can also apply these skills for supporting customers to troubleshoot and resolve their technology related issues.",
        signers=[("Antonio Cangiano", "Antonio Cangiano, Director, IBM Skills Network")],
        verify="https://coursera.org/verify/professional-cert/ZDY73VEKBSSD",
        blurb="Master the most up-to-date practical skills and tools used by IT support professionals and apply them in everyday professional settings — hardware, operating systems, networking, cybersecurity, cloud, databases, and customer service.",
        skills=["Cloud Infrastructure", "Information Technology", "Cloud Security", "Cloud Platforms",
                "Encryption", "Relational Databases", "Cloud Management", "IT Service Management",
                "General Networking", "Technical Support", "Cloud Services", "Customer Service"],
    ),
}

COURSERA_CSS = TOPBAR_CSS + """
  body { margin:0; background:#fff; color:#1f1f1f; font-family:"Source Sans Pro","Source Sans 3","Segoe UI",Roboto,Arial,sans-serif; font-size:16px; line-height:1.5; }
  .util-bar { background:#000; color:#a6a6a6; display:flex; gap:24px; padding:0 24px; font-size:13px; }
  .util-bar span { padding:11px 0; white-space:nowrap; }
  .util-bar .active { color:#fff; font-weight:600; box-shadow:inset 0 -3px 0 #fff; }
  .site-hd { display:flex; align-items:center; gap:22px; padding:0 24px; height:64px; border-bottom:1px solid #e5e5e5; background:#fff; }
  .cs-logo img { height:26px; display:block; }
  .nav-item { font-size:14px; color:#1f1f1f; display:inline-flex; align-items:center; gap:4px; white-space:nowrap; }
  .search-box { flex:1; max-width:520px; display:flex; align-items:center; justify-content:space-between; gap:8px; height:40px; border:1px solid #c4c4c4; border-radius:999px; padding:0 4px 0 20px; color:#6b6b6b; font-size:14px; }
  .search-btn { width:32px; height:32px; border-radius:50%; background:#0056d2; display:grid; place-items:center; }
  .hd-right { margin-left:auto; display:flex; align-items:center; gap:16px; }
  .login { color:#0056d2; font-size:14px; font-weight:600; }
  .join { border:1px solid #0056d2; color:#0056d2; border-radius:4px; padding:9px 16px; font-size:14px; font-weight:600; white-space:nowrap; }
  .page { max-width:1200px; margin:0 auto; padding:46px 64px 40px; }
  .eyebrow { font-size:13px; color:#5c5c5c; margin:0 0 8px; }
  .page h1 { font-size:40px; font-weight:600; letter-spacing:-.5px; line-height:1.2; margin:0 0 32px; color:#1f1f1f; }
  .two-col { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:48px; align-items:start; }
  .done-card { background:#e3eefb; border-radius:8px; padding:32px; display:flex; gap:24px; align-items:flex-start; min-height:260px; }
  .avatar-wrap { position:relative; flex:0 0 72px; width:72px; height:72px; }
  .avatar { width:72px; height:72px; border-radius:50%; background:#c9d6e4; display:grid; place-items:center; overflow:hidden; }
  .avatar svg { width:48px; height:48px; }
  .check { position:absolute; top:-2px; right:-2px; width:20px; height:20px; border-radius:50%; background:#fff; display:grid; place-items:center; box-shadow:0 0 0 1px #dfe8f5; }
  .completed-by { font-size:20px; font-weight:700; margin:0; }
  .completed-date { font-size:16px; font-weight:700; margin:8px 0 0; }
  .verify-sentence { font-size:16px; margin:12px 0 0; line-height:1.5; }
  .v-link { color:#0056d2; text-decoration:underline; }
  .cert-completed { font-size:16px; font-weight:700; margin:20px 0 0; }
  .cert { container-type:inline-size; position:relative; aspect-ratio:1772/928; display:flex; border:1px solid #e0e0e0; border-radius:2px; overflow:hidden; background:#fff; box-shadow:0 1px 4px rgba(0,0,0,.12); }
  .cert-band { flex:0 0 21%; width:21%; background:linear-gradient(160deg,#dbe4ee 0%,#cfd9e5 100%); padding:3cqw 1.6cqw 2cqw; display:flex; flex-direction:column; align-items:center; position:relative; overflow:hidden; }
  .cert-band::before { content:""; position:absolute; left:0; top:0; width:100%; height:30%; background:linear-gradient(135deg,#5c7185 0%,#7b8ea3 45%,transparent 75%); clip-path:polygon(0 0,100% 0,100% 68%,0 100%); opacity:.85; }
  .seal { position:relative; z-index:1; width:9.4cqw; height:9.4cqw; border-radius:50%; background:#fff; border:1px solid #9fb0c2; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; box-shadow:inset 0 0 0 0.3cqw #fff, inset 0 0 0 0.34cqw #b9c6d4; }
  .seal-top { font-size:.55cqw; letter-spacing:.06em; color:#33465c; font-weight:700; }
  .seal-word { font-size:1.2cqw; font-weight:700; color:#1f1f1f; letter-spacing:-.02em; }
  .seal-bottom { font-size:.45cqw; letter-spacing:.05em; color:#33465c; font-weight:700; }
  .band-bar { width:100%; background:#5b7085; color:#fff; text-align:center; font-size:.95cqw; font-weight:700; padding:.35cqw 0; margin-top:1.4cqw; }
  .band-courses { list-style:none; margin:1cqw 0 0; padding:0; width:100%; }
  .band-courses li { font-size:.62cqw; line-height:1.35; color:#1f1f1f; margin-bottom:.55cqw; }
  .cert-body { flex:1; padding:3.2cqw 4cqw 2.4cqw 3.6cqw; position:relative; display:flex; flex-direction:column; }
  .cert-logos { display:flex; gap:1cqw; margin-bottom:1.6cqw; }
  .cert-logos .lg-box { border:1px solid #d5d5d5; width:7.4cqw; height:7.4cqw; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; padding:.4cqw; }
  .lg-pa .p1 { font-size:1.15cqw; font-weight:700; color:#e8452c; letter-spacing:-.02em; }
  .lg-pa .p2 { font-size:.42cqw; color:#333; letter-spacing:.08em; font-weight:700; }
  .lg-pa .p3 { font-size:.55cqw; font-weight:800; color:#111; line-height:1.1; margin-top:.35cqw; }
  .lg-sf { background:#00a1e0; border-radius:.6cqw; color:#fff; font-size:1.05cqw; font-weight:700; display:flex; align-items:center; justify-content:center; width:7.4cqw; height:7.4cqw; }
  .lg-ps { font-size:.72cqw; font-weight:700; color:#555; letter-spacing:.08em; }
  .lg-ps .ps-mark { width:2cqw; height:2cqw; margin:0 auto .4cqw; background:conic-gradient(#e8452c 0 25%,#f2a13b 0 50%,#2b6cb0 0 75%,#e8452c 0); border-radius:.3cqw; }
  .lg-ibm { font-size:2.3cqw; font-weight:900; color:#1f70c1; letter-spacing:-.04em; font-family:Georgia,serif; }
  .lg-ibm small { font-size:.6cqw; vertical-align:top; }
  .cert-date { margin:0; font-size:.95cqw; color:#1f1f1f; }
  .cert-name { margin:.3cqw 0 0; font-size:2.35cqw; font-weight:700; letter-spacing:-.02em; line-height:1.1; }
  .cert-line { margin:.6cqw 0 0; font-size:.95cqw; color:#1f1f1f; font-family:Georgia,serif; }
  .cert-title { margin:.7cqw 0 0; font-size:3.05cqw; font-weight:700; line-height:1.08; letter-spacing:-.02em; max-width:85%; }
  .cert-desc { margin:1cqw 0 0; font-size:.72cqw; line-height:1.45; color:#1f1f1f; max-width:82%; }
  .cert-sign { position:absolute; right:4cqw; top:7.4cqw; text-align:center; width:14cqw; }
  .cert-sign .sig { font-family:"Snell Roundhand","Brush Script MT","Segoe Script",cursive; font-size:1.7cqw; line-height:1.1; color:#1f1f1f; }
  .cert-sign .sig-print { font-size:.5cqw; color:#333; margin-top:.3cqw; line-height:1.25; }
  .cert-fine { position:absolute; left:3.6cqw; bottom:2.4cqw; margin:0; font-size:.5cqw; line-height:1.4; color:#555; max-width:46%; }
  .cert-verify { position:absolute; right:4cqw; bottom:2.4cqw; margin:0; text-align:right; font-size:.6cqw; color:#1f1f1f; line-height:1.45; }
  .cert-verify .u { color:#0056d2; text-decoration:underline; }
  .course-sec { margin-top:56px; }
  .course-sec h2 { font-size:32px; font-weight:600; margin:0 0 6px; letter-spacing:-.02em; }
  .course-sec .sub { font-size:14px; color:#5c5c5c; margin:0 0 18px; }
  .course-grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(230px,1fr)); gap:14px; }
  .course-card { border:1px solid #e5e5e5; border-radius:8px; padding:14px 16px; background:#fff; }
  .course-card .cc-top { height:34px; border-radius:5px; background:linear-gradient(90deg,#0056d2,#3d8bfd); margin-bottom:10px; opacity:.9; }
  .course-card b { display:block; font-size:14.5px; line-height:1.3; margin-bottom:6px; }
  .course-card span { font-size:12.5px; color:#5c5c5c; }
  .chips { display:flex; flex-wrap:wrap; gap:8px; }
  .chip { border:1px solid #d9dee6; border-radius:999px; padding:4px 11px; font-size:13px; color:#333b47; background:#f7f8fa; }
  .blurb { margin:22px 0 0; font-size:15px; color:#333b47; max-width:760px; }
  .site-ft { background:#f5f5f5; padding:40px 24px 26px; margin-top:60px; }
  .ft-cols { max-width:1200px; margin:0 auto; display:grid; grid-template-columns:repeat(4,1fr); gap:24px; }
  .ft-cols h4 { font-size:15px; margin:0 0 10px; }
  .ft-cols p { font-size:13.5px; margin:7px 0; color:#1f1f1f; }
  .ft-note { max-width:1200px; margin:26px auto 0; padding-top:16px; border-top:1px solid #d9d9d9; font-size:12.5px; color:#5c5c5c; }
  @media (max-width:900px) {
    .util-bar { overflow-x:auto; }
    .nav-item { display:none; }
    .page { padding:26px 18px 30px; }
    .page h1 { font-size:29px; margin-bottom:22px; }
    .two-col { grid-template-columns:1fr; gap:24px; }
    .ft-cols { grid-template-columns:repeat(2,1fr); }
  }
"""


def coursera_logo_html(slug):
    if slug == "palo-alto-cybersecurity":
        return ('<div class="lg-box lg-pa"><span class="p1">paloalto</span><span class="p2">NETWORKS</span>'
                '<span class="p3">CYBERSECURITY<br>ACADEMY</span></div>')
    if slug == "salesforce-sales-operations":
        return ('<div class="lg-sf">salesforce</div>'
                '<div class="lg-box lg-ps"><span class="ps-mark"></span>PATHSTREAM</div>')
    return '<div class="lg-box lg-ibm">IBM<small>®</small></div>'


def coursera_page(c):
    x = COURSERA_EXTRA[c["slug"]]
    prefix = prefix_for(c["path"])
    n = len(x["courses"])
    band_courses = "".join(f"<li>{e(t)}</li>" for t in x["courses"])
    signers = "".join(
        f'<div class="sig">{e(script)}</div><div class="sig-print">{e(printed)}</div>'
        for script, printed in x["signers"])
    skills = "".join(f'<span class="chip">{e(s)}</span>' for s in x["skills"])
    course_cards = "".join(
        f'<div class="course-card"><div class="cc-top"></div><b>{e(t)}</b>'
        f'<span>Course certificate · {e(c["issuer"])}</span></div>' for t in x["courses"])
    body = f"""{topbar(prefix)}
<div class="util-bar"><span class="active">For Individuals</span><span>For Businesses</span><span>For Universities</span><span>For Governments</span></div>
<header class="site-hd">
  <a class="cs-logo" href="{prefix}index.html"><img src="{prefix}assets/coursera-logo.svg" alt="Coursera"></a>
  <span class="nav-item">Explore <svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="#1f1f1f" stroke-width="2.5"><path d="M6 9l6 6 6-6"/></svg></span>
  <span class="nav-item">Degrees</span>
  <div class="search-box"><span>What do you want to learn?</span><span class="search-btn"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4"><circle cx="11" cy="11" r="7"/><line x1="16.5" y1="16.5" x2="21" y2="21"/></svg></span></div>
  <div class="hd-right"><span class="login">Log In</span><span class="join">Join for Free</span></div>
</header>
<main class="page">
  <p class="eyebrow">Specialization Certificate</p>
  <h1>{e(c['name'])}</h1>
  <div class="two-col">
    <div class="done-card">
      <div class="avatar-wrap">
        <div class="avatar"><svg viewBox="0 0 24 24" fill="#fff"><circle cx="12" cy="8.2" r="4.2"/><path d="M3.5 21c.8-4.2 4.2-6.6 8.5-6.6s7.7 2.4 8.5 6.6z"/></svg></div>
        <span class="check"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#1f1f1f" stroke-width="3"><path d="M5 12.5l4.5 4.5L19 7"/></svg></span>
      </div>
      <div>
        <p class="completed-by">Completed by <b>Anu Alli</b></p>
        <p class="completed-date">{e(full_date(c['completed']))}</p>
        <p class="verify-sentence">Anu Alli’s account is verified. Coursera certifies their successful completion of the <span class="v-link">{e(c['name'])} Specialization</span>.</p>
        <p class="cert-completed">Course Certificates Completed</p>
      </div>
    </div>
    <div class="cert" role="img" aria-label="Certificate of completion for Anu Alli — {e(c['name'])}">
      <div class="cert-band">
        <div class="seal"><span class="seal-top">LEARNING WITHOUT LIMITS</span><span class="seal-word">coursera</span><span class="seal-bottom">PROFESSIONAL CERTIFICATE</span></div>
        <div class="band-bar">{n} Courses</div>
        <ul class="band-courses">{band_courses}</ul>
      </div>
      <div class="cert-body">
        <div class="cert-logos">{coursera_logo_html(c['slug'])}</div>
        <p class="cert-date">{e(full_date(x['cert_date']))}</p>
        <p class="cert-name">Anu Alli</p>
        <p class="cert-line">has successfully completed the online Professional Certificate</p>
        <p class="cert-title">{e(c['name'])}</p>
        <p class="cert-desc">{e(x['cert_desc'])}</p>
        <div class="cert-sign">{signers}</div>
        <p class="cert-fine">This certificate attests to the learner's completion of an online program delivered via Coursera. It does not constitute formal enrollment at any university or entity and does not itself grant academic credit, grades, or a degree. Institutions or organizations may, at their discretion, recognize this learning toward their own programs or credentials.</p>
        <p class="cert-verify">Verify this certificate at:<br><span class="u">{e(x['verify'])}</span></p>
      </div>
    </div>
  </div>
  <p class="blurb">{e(x['blurb'])}</p>
  <div class="chips" style="margin-top:12px">{skills}</div>
  <section class="course-sec">
    <h2>Course Certificates</h2>
    <p class="sub">Earned after completing each course in the Specialization.</p>
    <div class="course-grid">{course_cards}</div>
  </section>
</main>
<footer class="site-ft">
  <div class="ft-cols">
    <div><h4>Skills</h4><p>Data Science</p><p>Business</p><p>Computer Science</p><p>Information Technology</p></div>
    <div><h4>Professional Certificates</h4><p>Google</p><p>IBM</p><p>Meta</p><p>Salesforce</p></div>
    <div><h4>Courses &amp; Specializations</h4><p>Cybersecurity</p><p>Cloud Computing</p><p>Networking</p><p>Artificial Intelligence</p></div>
    <div><h4>Career Resources</h4><p>Resume</p><p>Interview Prep</p><p>Career Guides</p><p>Salary Calculator</p></div>
  </div>
  <div class="ft-note">© 2026 Coursera Inc. All rights reserved. · {e(DISCLAIMER)}</div>
</footer>"""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['name'])} | Coursera</title>
<meta name="robots" content="noindex">
<style>{COURSERA_CSS}</style>
</head>
<body>
{body}
</body>
</html>"""


# ================================================================ MICROSOFT LEARN
MS_EXTRA = {
    "azure-ai-fundamentals": dict(
        skills=["Identify AI concepts and capabilities", "Implement AI solutions with Microsoft Foundry"],
    ),
    "azure-fundamentals": dict(
        skills=["Describe cloud concepts", "Describe Azure architecture and services",
                "Describe Azure management and governance"],
    ),
}

MS_CSS = TOPBAR_CSS + """
  body { margin:0; background:#fff; color:#171717; font-family:"Segoe UI","Segoe UI Variable Text",-apple-system,"Helvetica Neue",Helvetica,Arial,sans-serif; font-size:15px; line-height:1.4; }
  .ms-nav { display:flex; align-items:center; gap:24px; padding:0 24px; height:52px; border-bottom:1px solid #e6e6e6; background:#fff; }
  .ms-brand { display:flex; align-items:center; gap:10px; }
  .ms-squares { display:grid; grid-template-columns:8px 8px; grid-template-rows:8px 8px; gap:2px; }
  .ms-squares i { display:block; }
  .ms-squares i:nth-child(1) { background:#f25022; }
  .ms-squares i:nth-child(2) { background:#7fba00; }
  .ms-squares i:nth-child(3) { background:#00a4ef; }
  .ms-squares i:nth-child(4) { background:#ffb900; }
  .ms-learn { font-size:17px; font-weight:600; color:#171717; padding-left:10px; border-left:1px solid #d2d2d2; }
  .ms-links { display:flex; gap:22px; font-size:14px; color:#171717; }
  .ms-links span { display:inline-flex; gap:4px; align-items:center; white-space:nowrap; }
  .ms-right { margin-left:auto; display:flex; align-items:center; gap:18px; }
  .signin { color:#0067b8; font-size:14px; font-weight:600; }
  .ms-main { max-width:1180px; margin:0 auto; padding:26px 24px 44px; }
  .ms-main h1 { font-size:30px; font-weight:600; margin:0 0 14px; letter-spacing:-.01em; }
  .issued { font-size:15.5px; margin:0 0 12px; }
  .recipient { display:flex; align-items:center; gap:10px; margin-bottom:16px; }
  .ms-avatar { width:40px; height:40px; border-radius:50%; background:#7b2fa0; color:#fff; display:grid; place-items:center; font-weight:600; font-size:14px; }
  .recipient a { color:#0067b8; font-weight:600; font-size:15.5px; text-decoration:none; }
  .ms-hr { border:0; border-top:1px solid #e6e6e6; margin:0 0 26px; }
  .ms-cols { display:grid; grid-template-columns:minmax(0,1fr) 270px; gap:34px; align-items:start; }
  .cert-wrap { background:#1b3a6b; border-radius:6px; padding:36px; background-image:repeating-linear-gradient(45deg,rgba(255,255,255,.045) 0 1px,transparent 1px 26px),repeating-linear-gradient(-45deg,rgba(255,255,255,.045) 0 1px,transparent 1px 26px); }
  .cert-inner { background:#fff; border-radius:4px; padding:20px 26px 22px; text-align:center; box-shadow:0 2px 8px rgba(0,0,0,.16); }
  .ms-logo-row { display:flex; align-items:center; justify-content:center; gap:8px; margin-bottom:10px; }
  .ms-logo-row .ms-squares { grid-template-columns:7px 7px; grid-template-rows:7px 7px; gap:1.6px; }
  .ms-word { color:#737373; font-size:16px; font-weight:600; letter-spacing:-.01em; }
  .c-name { font-size:21px; font-weight:700; margin:0; }
  .c-sub { font-size:12px; color:#505050; margin:5px 0 2px; }
  .c-title { font-size:15.5px; font-weight:700; margin:0; }
  .c-bottom { display:grid; grid-template-columns:1fr auto 1fr; align-items:center; gap:10px; margin-top:18px; text-align:left; }
  .c-details { font-size:10.5px; color:#505050; line-height:1.5; }
  .c-details p { margin:0; }
  .pill-verify { display:inline-block; margin-top:6px; border:1px solid #0067b8; color:#0067b8; border-radius:999px; padding:1px 8px; font-size:9.5px; font-weight:600; }
  .c-badge img { width:92px; display:block; }
  .c-sign { text-align:right; }
  .c-sign img { width:112px; height:auto; display:block; margin:0 auto; }
  
  .ms-side { font-size:14.5px; }
  .side-badge { width:104px; display:block; margin:0 auto 12px; }
  .status-row { display:flex; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:6px; }
  .status-row b { font-size:14.5px; }
  .pill-green { background:#107c10; color:#fff; border-radius:999px; padding:2px 10px; font-size:12px; font-weight:600; }
  .pill-blue { border:1px solid #0067b8; color:#0067b8; border-radius:999px; padding:2px 10px; font-size:11.5px; font-weight:600; }
  .kv { padding:13px 0; border-top:1px solid #e6e6e6; font-size:14px; }
  .view-link { color:#0067b8; font-weight:600; margin:14px 0 0; }
  .skills-h { font-size:20px; font-weight:600; margin:36px 0 10px; }
  .skill-line { font-size:15px; margin:4px 0; }
  .ms-foot { background:#f2f2f2; border-top:1px solid #e6e6e6; padding:18px 24px 26px; font-size:12.5px; color:#171717; }
  .ms-foot .row { display:flex; flex-wrap:wrap; gap:8px 22px; margin-bottom:10px; }
  .ms-foot .disc { color:#5f6b7a; font-size:11.5px; margin:12px 0 0; }
  @media (max-width:860px) {
    .ms-links { display:none; }
    .ms-cols { grid-template-columns:1fr; }
    .cert-wrap { padding:16px; }
    .c-bottom { grid-template-columns:1fr; justify-items:center; text-align:center; }
    .c-details { text-align:center; }
    .c-sign { text-align:center; }
  }
"""


def ms_page(m):
    x = MS_EXTRA[m["slug"]]
    prefix = prefix_for(m["path"])
    skill_lines = "".join(f'<p class="skill-line">{e(s)}</p>' for s in x["skills"])
    body = f"""{topbar(prefix)}
<header class="ms-nav">
  <div class="ms-brand"><span class="ms-squares"><i></i><i></i><i></i><i></i></span><span class="ms-learn">Learn</span></div>
  <nav class="ms-links"><span>Documentation <svg width="9" height="9" viewBox="0 0 24 24" fill="none" stroke="#171717" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></span><span>Training &amp; Labs <svg width="9" height="9" viewBox="0 0 24 24" fill="none" stroke="#171717" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></span><span>Q&amp;A <svg width="9" height="9" viewBox="0 0 24 24" fill="none" stroke="#171717" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></span><span>Topics <svg width="9" height="9" viewBox="0 0 24 24" fill="none" stroke="#171717" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></span></nav>
  <div class="ms-right"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#171717" stroke-width="2"><circle cx="11" cy="11" r="7"/><line x1="16.5" y1="16.5" x2="21" y2="21"/></svg><span class="signin">Sign in</span></div>
</header>
<main class="ms-main">
  <h1>{e(m['name'])}</h1>
  <p class="issued">Issued by Microsoft on {e(full_date(m['earned']))} to:</p>
  <div class="recipient"><span class="ms-avatar">AA</span><a href="{prefix}index.html">Anu Alli</a></div>
  <hr class="ms-hr">
  <div class="ms-cols">
    <section class="cert-wrap" aria-label="Microsoft certification certificate for Anu Alli">
      <div class="cert-inner">
        <div class="ms-logo-row"><span class="ms-squares"><i></i><i></i><i></i><i></i></span><span class="ms-word">Microsoft</span></div>
        <p class="c-name">Anu Alli</p>
        <p class="c-sub">has successfully passed all requirements for</p>
        <p class="c-title">{e(m['name'])}</p>
        <div class="c-bottom">
          <div class="c-details">
            <p>Credential ID: {e(m['credential_id'])}</p>
            <p>Certification number: {e(m['cert_number'])}</p>
            <p>Earned on: {e(full_date(m['earned']))}</p>
            <span class="pill-verify">&#10003; Online Verifiable</span>
          </div>
          <div class="c-badge"><img src="{prefix}assets/ms-badge-fundamentals.svg" alt="Microsoft Certified badge"></div>
          <div class="c-sign">
            <img src="{prefix}assets/ms-signature.png" alt="Satya Narayana Nadella signature">
          </div>
        </div>
      </div>
    </section>
    <aside class="ms-side">
      <img class="side-badge" src="{prefix}assets/ms-badge-fundamentals.svg" alt="Microsoft Certified badge">
      <div class="status-row"><b>Status</b><span class="pill-green">Active</span><span class="pill-blue">&#10003; Online Verifiable</span></div>
      <div class="kv">Credential ID: {e(m['credential_id'])}</div>
      <div class="kv">Certification number: {e(m['cert_number'])}</div>
      <div class="kv">Earned on: {e(full_date(m['earned']))}</div>
      <p class="view-link">View certification page</p>
    </aside>
  </div>
  <h2 class="skills-h">Skills measured:</h2>
  {skill_lines}
</main>
<footer class="ms-foot">
  <div class="row"><span>&#127760; English (United States)</span><span>Your Privacy Choices</span><span>&#9728; Theme &#9662;</span></div>
  <div class="row"><span>AI Disclaimer</span><span>Previous Versions</span><span>Blog &#8599;</span><span>Contribute</span><span>Privacy &#8599;</span><span>Consumer Health Privacy &#8599;</span><span>Terms of Use</span><span>Trademarks &#8599;</span><span>© Microsoft 2026</span></div>
  <p class="disc">{e(DISCLAIMER)}</p>
</footer>"""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Credentials - Anu Alli | Microsoft Learn</title>
<meta name="robots" content="noindex">
<style>{MS_CSS}</style>
</head>
<body>
{body}
</body>
</html>"""


written = 0
for b in credly + coursera + microsoft:
    if "slug" not in b or "path" not in b:
        raise SystemExit("missing slug/path on " + b.get("name", "?"))
    target_dir = os.path.join(BASE, b["path"])
    os.makedirs(target_dir, exist_ok=True)
    page = (credly_page(b) if b in credly else coursera_page(b) if b in coursera else ms_page(b))
    open(os.path.join(target_dir, "index.html"), "w", encoding="utf-8").write(page)
    # legacy redirect from certs/<slug>.html
    redirect = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
                f'<meta http-equiv="refresh" content="0; url=../{b["path"]}">'
                f'<link rel="canonical" href="../{b["path"]}"><title>Redirecting…</title></head>'
                f'<body><a href="../{b["path"]}">Open credential page</a></body></html>')
    open(os.path.join(OUT_DIR, b["slug"] + ".html"), "w", encoding="utf-8").write(redirect)
    written += 1
print("wrote", written, "credential pages + redirects")
