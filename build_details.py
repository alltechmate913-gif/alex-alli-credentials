#!/usr/bin/env python3
"""Generate per-credential detail pages for Alex Alli (duplicated records)."""
import html
import importlib.util
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE, "certs")
os.makedirs(OUT_DIR, exist_ok=True)

# Load the credential data defined in build.py (also rebuilds index.html)
spec = importlib.util.spec_from_file_location("cred_build", os.path.join(BASE, "build.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

credly, coursera, microsoft = mod.credly, mod.coursera, mod.microsoft
e = html.escape

CREDLY_EXTRA = {
    "comptia-security-plus": dict(
        criteria_label="Earning Criteria",
        criteria=[
            "Obtain the recommended experience -- CompTIA Network+ and two years of experience in IT administration with a security focus.",
            "Achieve a passing score on the CompTIA Security+ performance-based exam.",
            "Complete continuing education requirements for renewal.",
        ],
        standards="Accredited by ANSI to show compliance with the ISO 17024 Standard",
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
        skills=["Access Connectivity", "Architectures and Services", "Assurance and Automation", "Automation",
                "Connectivity", "Core Routing", "High Availability and Fast Convergence", "IP", "IP services",
                "Network Access", "Network Fundamentals", "Programmability", "Security", "Security Fundamentals"],
        description="Earners of Cisco CCNA - Implementing and Administering Cisco Solutions (CCNA) have demonstrated knowledge and skills related to network fundamentals, network access, IP connectivity, IP services, security fundamentals, and automation and programmability.",
    ),
    "comptia-cios": dict(
        criteria_label="Earning Criteria",
        criteria=["CompTIA A+ ce Certification", "CompTIA Network+ ce Certification"],
        standards=None,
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
        skills=["Bash", "Command Line", "DNS Client Configuration", "File Permissions", "Linux",
                "Linux File Permissions", "Linux User Management", "Open Source Software", "Security", "Shell Scripting"],
        description="The earner of this badge has demonstrated they have an understanding of the Linux and open source industry; have knowledge of the most popular open source applications; understand the major components of the Linux operating system; have the technical proficiency to work on the Linux command line; and have a basic understanding of security and administration.",
    ),
    "aws-solutions-architect-associate": dict(
        criteria_label="Certification Criteria",
        criteria=["Successfully passed the AWS Certified Solutions Architect – Associate exam."],
        standards=None,
        skills=["AWS", "AWS Certification", "AWS Cloud", "Amazon Web Services", "Cloud Architecture",
                "Cloud Certification", "Cloud Data", "Cloud Infrastructure", "Cloud Services"],
        description="Earners of this certification have a comprehensive understanding of AWS services and technologies. They demonstrated the ability to build secure and robust solutions using architectural design principles based on customer requirements. Badge owners are able to strategically design well-architected distributed systems that are scalable, resilient, efficient, and fault-tolerant.",
    ),
    "aws-cloud-practitioner": dict(
        criteria_label="Certification Criteria",
        criteria=["Successfully passed the AWS Certified Cloud Practitioner exam."],
        standards=None,
        skills=["AWS", "AWS Certification", "AWS Cloud", "Amazon Web Services", "Cloud Certification",
                "Cloud Computing", "Cloud Platform", "Cloud Services"],
        description="Earners of this certification have a fundamental understanding of IT services and their uses in the AWS Cloud. They demonstrated cloud fluency and foundational AWS knowledge. Badge owners are able to identify essential AWS services necessary to set up AWS-focused projects.",
    ),
}

COURSERA_EXTRA = {
    "palo-alto-cybersecurity": dict(
        courses=None,
        blurb="The Palo Alto Networks Cybersecurity Specialization prepares students for entry-level cybersecurity careers, with an emphasis on the fundamentals of networking, network security, cloud security, and security operations related to Palo Alto Networks technology.",
        skills=["Networking", "Network Security", "Cloud Security", "Security Operations"],
    ),
    "salesforce-sales-operations": dict(
        courses=["Sales and CRM Overview", "Lead Management in Salesforce",
                 "Opportunity Management in Salesforce",
                 "Reports, Dashboards, and Customer Success in Salesforce"],
        blurb="Build reports, charts and dashboards in Salesforce to communicate relevant information about sales performance to stakeholders and executives, and use Salesforce Sales Cloud Lightning to manage accounts, opportunities, products, quotes, and contracts.",
        skills=["Dashboard", "Campaign Management", "Data Management", "Sales Support", "Sales Operations",
                "Order Management", "Closing (Sales)", "CRM Software", "Customer and Client Support",
                "Sales Process", "Order Entry", "Data Visualization"],
    ),
    "ibm-it-support": dict(
        courses=["Introduction to Technical Support", "Introduction to Hardware and Operating Systems",
                 "Introduction to Software, Programming, and Databases", "Introduction to Networking and Storage",
                 "Introduction to Cybersecurity Essentials", "Introduction to Cloud Computing",
                 "Practice Exam for CompTIA Tech+ Certification", "Technical Support (IT) Case Studies and Capstone",
                 "Tech Support Career Guide and Interview Preparation"],
        blurb="Master the most up-to-date practical skills and tools used by IT support professionals and apply them in everyday professional settings — hardware, operating systems, networking, cybersecurity, cloud, databases, and customer service.",
        skills=["Cloud Infrastructure", "Information Technology", "Cloud Security", "Cloud Platforms",
                "Encryption", "Relational Databases", "Cloud Management", "IT Service Management",
                "General Networking", "Technical Support", "Cloud Services", "Customer Service"],
    ),
}

MS_EXTRA = {
    "azure-ai-fundamentals": dict(
        skills=["Identify AI concepts and capabilities", "Implement AI solutions with Microsoft Foundry"],
        cert_page="https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-fundamentals/",
    ),
    "azure-fundamentals": dict(
        skills=["Describe cloud concepts", "Describe Azure architecture and services",
                "Describe Azure management and governance"],
        cert_page="https://learn.microsoft.com/en-us/credentials/certifications/azure-fundamentals/",
    ),
}

COMMON_CSS = """
  * { box-sizing:border-box; }
  html { scroll-behavior:smooth; }
  body { margin:0; color:#1b1f24; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif; -webkit-font-smoothing:antialiased; line-height:1.5; }
  a { color:inherit; }
  .topbar { display:flex; align-items:center; justify-content:space-between; gap:12px; padding:11px 20px; font-size:.8rem; border-bottom:1px solid #e3e6ea; background:#fff; }
  .topbar a { text-decoration:none; font-weight:650; }
  .topbar a:hover { text-decoration:underline; }
  .topbar .tag { color:#6b7280; }
  .wrap { max-width:860px; margin:0 auto; padding:26px 18px 60px; }
  h1 { letter-spacing:-.02em; }
  .chips { display:flex; flex-wrap:wrap; gap:7px; }
  .chip { background:#f1f2f5; border:1px solid #e3e5e9; border-radius:999px; padding:4px 10px; font-size:.78rem; color:#333b47; }
  h2 { font-size:1.02rem; margin:26px 0 8px; letter-spacing:-.01em; }
  ul { margin:0; padding-left:20px; color:#333b47; }
  li { margin:4px 0; }
  .foot { margin-top:34px; padding-top:14px; border-top:1px solid #e3e6ea; color:#6b7280; font-size:.78rem; }
  @media (max-width:640px) { .wrap { padding:18px 14px 44px; } }
"""


def shell(title, bar_bg, bar_fg, bar_left, bar_right, body, extra_css=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} — Alex Alli</title>
<meta name="robots" content="noindex">
<style>
{COMMON_CSS}
{extra_css}
</style>
</head>
<body>
<div class="topbar"><a href="../index.html">&#8592; Alex Alli · All credentials</a><span class="tag">Credential record</span></div>
<div class="sitebar" style="background:{bar_bg};color:{bar_fg}">{bar_left}<span class="sitebar-r">{bar_right}</span></div>
<div class="wrap">
{body}
<p class="foot">Duplicated credential record for Alex Alli — mirrored from the issuing organization’s public credential record. All credential names and marks belong to their respective owners.</p>
</div>
</body>
</html>
"""


def credly_page(b):
    x = CREDLY_EXTRA[b["slug"]]
    expiry = e(b["expires"]) if b["expires"] else "No expiration"
    criteria = "".join(f"<li>{e(c)}</li>" for c in x["criteria"])
    skills = "".join(f'<span class="chip">{e(s)}</span>' for s in x["skills"])
    standards = f'<h2>Standards</h2><p class="muted">{e(x["standards"])}</p>' if x.get("standards") else ""
    body = f"""
<p class="issued">This badge was issued to <b>Alex Alli</b></p>
<div class="badge-card">
  <div class="badge-art"><img src="../assets/sq-{e(os.path.basename(b['image']).replace('sq-', ''))}" alt="{e(b['name'])} badge"></div>
  <div class="badge-info">
    <h1>{e(b['name'])}</h1>
    <p class="issuer">Issued by {e(b['issuer'])}</p>
    <div class="meta">
      <div><span class="lbl">Date issued</span><b>{e(b['issued'])}</b></div>
      <div><span class="lbl">Expires</span><b>{expiry}</b></div>
    </div>
    <p class="desc">{e(x['description'])}</p>
  </div>
</div>
<h2>{e(x['criteria_label'])}</h2>
<ul>{criteria}</ul>
<h2>Skills</h2>
<div class="chips">{skills}</div>
{standards}
"""
    css = """
  body { background:#f4f5f7; }
  .sitebar { display:flex; align-items:center; justify-content:space-between; padding:13px 20px; font-weight:800; font-size:1.12rem; letter-spacing:-.02em; }
  .sitebar-r { font-size:.72rem; font-weight:600; letter-spacing:.08em; text-transform:uppercase; opacity:.75; }
  .issued { color:#5b6472; font-size:.92rem; margin:0 0 14px; }
  .issued b { color:#1b1f24; }
  .badge-card { background:#fff; border:1px solid #e4e6ea; border-radius:16px; padding:26px; display:flex; gap:26px; align-items:flex-start; box-shadow:0 12px 30px -26px rgba(0,0,0,.35); }
  .badge-art { flex:0 0 200px; width:200px; height:200px; border-radius:14px; background:#fff; border:1px solid #e9eaee; display:grid; place-items:center; overflow:hidden; }
  .badge-art img { width:100%; height:100%; object-fit:contain; display:block; }
  .badge-info h1 { font-size:1.45rem; line-height:1.22; margin:2px 0 6px; }
  .issuer { margin:0 0 14px; color:#5b6472; font-size:.9rem; }
  .meta { display:flex; gap:28px; margin:0 0 14px; }
  .lbl { display:block; font-size:.68rem; text-transform:uppercase; letter-spacing:.09em; color:#6b7280; font-weight:700; }
  .meta b { font-size:.9rem; font-weight:600; }
  .desc { color:#333b47; font-size:.9rem; margin:0; }
  .muted { color:#333b47; font-size:.9rem; margin:0; }
  @media (max-width:640px) { .badge-card { flex-direction:column; gap:18px; padding:20px; } .badge-art { flex-basis:150px; width:150px; height:150px; } }
"""
    return shell(b["name"], "#2f2a6b", "#ffffff", "Credly", "Badge record", body, css)


def coursera_page(c):
    x = COURSERA_EXTRA[c["slug"]]
    skills = "".join(f'<span class="chip">{e(s)}</span>' for s in x["skills"])
    courses_html = ""
    if x.get("courses"):
        items = "".join(f'<li><span class="tick">&#10003;</span>{e(t)}</li>' for t in x["courses"])
        courses_html = f'<h2>Course Certificates Completed</h2><ul class="courses">{items}</ul>'
    body = f"""
<div class="cert-head">
  <span class="type">{e(c['kind'])}</span>
  <h1>{e(c['name'])}</h1>
  <p class="issuer">{e(c['issuer'])}</p>
</div>
<div class="cert-panel">
  <div class="cert-mark">C</div>
  <div class="cert-text">
    <span class="lbl">Completed by</span>
    <b class="name">Alex Alli</b>
    <span class="date">{e(c['completed'])}</span>
  </div>
</div>
<p class="verify-note">Alex Alli’s account is verified. Coursera certifies their successful completion of the {e(c['name'])} {e(c['kind'])}.</p>
<p class="blurb">{e(x['blurb'])}</p>
<h2>Skills you will gain</h2>
<div class="chips">{skills}</div>
{courses_html}
"""
    css = """
  body { background:#fff; }
  .sitebar { display:flex; align-items:center; justify-content:space-between; padding:13px 20px; font-weight:800; font-size:1.18rem; letter-spacing:-.03em; }
  .sitebar-r { font-size:.72rem; font-weight:600; letter-spacing:.08em; text-transform:uppercase; opacity:.85; }
  .cert-head { padding:18px 0 4px; }
  .type { display:inline-block; color:#0056d2; font-weight:750; text-transform:uppercase; letter-spacing:.09em; font-size:.7rem; }
  .cert-head h1 { font-size:clamp(1.6rem,4vw,2.1rem); margin:8px 0 4px; }
  .issuer { color:#5b6472; margin:0; font-size:.95rem; }
  .cert-panel { margin:20px 0 18px; border:1px solid #dfe3ea; border-radius:14px; padding:24px; display:flex; align-items:center; gap:20px; background:linear-gradient(135deg,#ffffff 0%,#f5f9ff 100%); box-shadow:0 14px 34px -28px rgba(0,44,120,.45); }
  .cert-mark { flex:0 0 62px; width:62px; height:62px; border-radius:14px; background:#0056d2; color:#fff; display:grid; place-items:center; font-weight:800; font-size:1.7rem; }
  .cert-text { display:flex; flex-direction:column; }
  .cert-text .lbl { font-size:.68rem; text-transform:uppercase; letter-spacing:.09em; color:#6b7280; font-weight:700; }
  .cert-text .name { font-size:1.35rem; letter-spacing:-.02em; }
  .cert-text .date { color:#5b6472; font-size:.86rem; }
  .verify-note { background:#f2f6ff; border:1px solid #d6e2fb; border-radius:12px; padding:13px 16px; color:#243b67; font-size:.88rem; margin:0 0 16px; }
  .blurb { color:#333b47; font-size:.92rem; margin:0 0 4px; }
  .courses { list-style:none; padding:0; }
  .courses li { display:flex; gap:9px; align-items:flex-start; padding:7px 0; border-bottom:1px solid #eef0f4; font-size:.9rem; }
  .tick { color:#0056d2; font-weight:800; }
"""
    return shell(c["name"], "#0056d2", "#ffffff", "coursera", "Accomplishment record", body, css)


def ms_page(m):
    x = MS_EXTRA[m["slug"]]
    skills = "".join(f"<li>{e(s)}</li>" for s in x["skills"])
    body = f"""
<div class="cred-head">
  <div class="ms-mark"><span class="ms-grid"><i></i><i></i><i></i><i></i></span></div>
  <div>
    <span class="type">Microsoft Certified</span>
    <h1>{e(m['name'])}</h1>
    <p class="issued">Issued by Microsoft on {e(m['earned'])} to: <b>Alex Alli</b></p>
  </div>
</div>
<div class="cred-card">
  <p class="passed">Alex Alli has successfully passed all requirements for <b>{e(m['name'])}</b>.</p>
  <div class="id-grid">
    <div class="id-cell"><span class="lbl">Credential ID</span><b>{e(m['credential_id'])}</b></div>
    <div class="id-cell"><span class="lbl">Certification number</span><b>{e(m['cert_number'])}</b></div>
    <div class="id-cell"><span class="lbl">Earned on</span><b>{e(m['earned'])}</b></div>
    <div class="id-cell"><span class="lbl">Status</span><b class="active">Active</b></div>
  </div>
  <h2>Skills measured</h2>
  <ul>{skills}</ul>
  <p class="lang">Language: English (United States)</p>
</div>
"""
    css = """
  body { background:#f3f2f1; }
  .sitebar { display:flex; align-items:center; justify-content:space-between; padding:12px 20px; font-weight:700; font-size:1rem; }
  .sitebar-r { font-size:.72rem; font-weight:600; letter-spacing:.08em; text-transform:uppercase; opacity:.8; }
  .cred-head { display:flex; gap:18px; align-items:flex-start; padding:18px 0 16px; }
  .ms-mark { flex:0 0 60px; width:60px; height:60px; border-radius:10px; background:#0f6cbd; display:grid; place-items:center; }
  .ms-grid { display:grid; grid-template-columns:10px 10px; grid-template-rows:10px 10px; gap:3px; }
  .ms-grid i { background:#fff; display:block; border-radius:1px; }
  .type { display:inline-block; color:#0f6cbd; font-weight:750; text-transform:uppercase; letter-spacing:.08em; font-size:.7rem; }
  .cred-head h1 { font-size:clamp(1.45rem,3.6vw,1.9rem); margin:6px 0 6px; }
  .issued { color:#5f6b7a; margin:0; font-size:.9rem; }
  .issued b { color:#1b1f24; }
  .cred-card { background:#fff; border:1px solid #e1dfdd; border-radius:10px; padding:24px; box-shadow:0 12px 30px -28px rgba(0,0,0,.4); }
  .passed { margin:0 0 16px; font-size:.95rem; color:#333b47; }
  .id-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:10px; margin-bottom:6px; }
  .id-cell { border:1px solid #e6e4e2; border-radius:8px; padding:9px 12px; background:#fafaf9; }
  .lbl { display:block; font-size:.66rem; text-transform:uppercase; letter-spacing:.08em; color:#6a737d; font-weight:700; }
  .id-cell b { font-size:.86rem; word-break:break-all; }
  .active { color:#107c10; }
  .lang { color:#5f6b7a; font-size:.82rem; margin:14px 0 0; }
"""
    return shell(m["name"], "#0f6cbd", "#ffffff", "Microsoft Learn", "Credentials", body, css)


written = 0
for b in credly:
    p = os.path.join(OUT_DIR, b["slug"] + ".html")
    open(p, "w", encoding="utf-8").write(credly_page(b))
    written += 1
for c in coursera:
    p = os.path.join(OUT_DIR, c["slug"] + ".html")
    open(p, "w", encoding="utf-8").write(coursera_page(c))
    written += 1
for m in microsoft:
    p = os.path.join(OUT_DIR, m["slug"] + ".html")
    open(p, "w", encoding="utf-8").write(ms_page(m))
    written += 1
print("wrote", written, "credential pages to", OUT_DIR)
