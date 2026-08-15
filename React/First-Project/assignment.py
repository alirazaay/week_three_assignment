from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import (HexColor, white, black)
from reportlab.lib.units import cm, mm
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether
)
from reportlab.platypus import ListFlowable, ListItem
from reportlab.lib import colors
import os

# ── Color Palette ──────────────────────────────────────────────────────────────
C_BG        = HexColor("#0F172A")   # dark navy  (cover bg)
C_ACCENT    = HexColor("#00D084")   # green      (headings / highlights)
C_ACCENT2   = HexColor("#38BDF8")   # sky-blue   (sub-accents)
C_CARD      = HexColor("#1E293B")   # code-block bg
C_BORDER    = HexColor("#334155")   # subtle border
C_TEXT      = HexColor("#1E293B")   # body text
C_MUTED     = HexColor("#64748B")   # muted / labels
C_YELLOW    = HexColor("#F59E0B")   # warning / tip callout
C_RED       = HexColor("#EF4444")   # error
C_H1        = HexColor("#0F172A")
C_H2        = HexColor("#00A86B")
C_H3        = HexColor("#0EA5E9")
C_CODE_TEXT = HexColor("#E2E8F0")
C_INLINE    = HexColor("#F1F5F9")

PAGE_W, PAGE_H = A4

# ── Style Factory ──────────────────────────────────────────────────────────────
def make_styles():
    base = getSampleStyleSheet()

    def P(name, **kw):
        return ParagraphStyle(name, **kw)

    styles = {
        "cover_title": P("cover_title",
            fontName="Helvetica-Bold", fontSize=36, leading=44,
            textColor=white, alignment=TA_CENTER, spaceAfter=8),

        "cover_sub": P("cover_sub",
            fontName="Helvetica", fontSize=16, leading=22,
            textColor=HexColor("#94A3B8"), alignment=TA_CENTER, spaceAfter=6),

        "cover_badge": P("cover_badge",
            fontName="Helvetica-Bold", fontSize=11, leading=14,
            textColor=C_ACCENT, alignment=TA_CENTER, spaceAfter=4),

        "h1": P("h1",
            fontName="Helvetica-Bold", fontSize=22, leading=28,
            textColor=C_H1, spaceBefore=18, spaceAfter=8,
            borderPad=4),

        "h2": P("h2",
            fontName="Helvetica-Bold", fontSize=16, leading=20,
            textColor=C_H2, spaceBefore=14, spaceAfter=6),

        "h3": P("h3",
            fontName="Helvetica-Bold", fontSize=13, leading=17,
            textColor=C_H3, spaceBefore=10, spaceAfter=4),

        "body": P("body",
            fontName="Helvetica", fontSize=10.5, leading=17,
            textColor=C_TEXT, spaceBefore=3, spaceAfter=4,
            alignment=TA_JUSTIFY),

        "body_bold": P("body_bold",
            fontName="Helvetica-Bold", fontSize=10.5, leading=16,
            textColor=C_TEXT, spaceBefore=2, spaceAfter=3),

        "code": P("code",
            fontName="Courier", fontSize=8.8, leading=13,
            textColor=C_CODE_TEXT, backColor=C_CARD,
            spaceBefore=2, spaceAfter=2,
            leftIndent=10, rightIndent=10,
            borderPad=6),

        "code_label": P("code_label",
            fontName="Helvetica-Bold", fontSize=8, leading=10,
            textColor=C_ACCENT, spaceBefore=8, spaceAfter=1),

        "tip": P("tip",
            fontName="Helvetica", fontSize=10, leading=15,
            textColor=HexColor("#1C1C1C"), spaceBefore=4, spaceAfter=4,
            leftIndent=12),

        "warn": P("warn",
            fontName="Helvetica", fontSize=10, leading=15,
            textColor=HexColor("#1C1C1C"), spaceBefore=4, spaceAfter=4,
            leftIndent=12),

        "bullet": P("bullet",
            fontName="Helvetica", fontSize=10.5, leading=16,
            textColor=C_TEXT, spaceBefore=1, spaceAfter=1,
            leftIndent=16, bulletIndent=4),

        "toc_h": P("toc_h",
            fontName="Helvetica-Bold", fontSize=11, leading=16,
            textColor=C_H1, spaceBefore=2, spaceAfter=1),

        "toc_item": P("toc_item",
            fontName="Helvetica", fontSize=10, leading=15,
            textColor=C_MUTED, leftIndent=16, spaceBefore=1),

        "interview_q": P("interview_q",
            fontName="Helvetica-Bold", fontSize=10.5, leading=15,
            textColor=C_H1, spaceBefore=6, spaceAfter=2,
            leftIndent=0),

        "interview_a": P("interview_a",
            fontName="Helvetica", fontSize=10, leading=15,
            textColor=C_TEXT, spaceBefore=0, spaceAfter=4,
            leftIndent=16),

        "caption": P("caption",
            fontName="Helvetica-Oblique", fontSize=9, leading=12,
            textColor=C_MUTED, alignment=TA_CENTER,
            spaceBefore=2, spaceAfter=6),
    }
    return styles

S = make_styles()

# ── Helpers ───────────────────────────────────────────────────────────────────
def HR(color=C_BORDER, thickness=0.6, space=6):
    return HRFlowable(width="100%", thickness=thickness,
                      color=color, spaceAfter=space, spaceBefore=space)

def sp(n=6):
    return Spacer(1, n)

def h1(txt):
    num = txt.split(".")[0] if txt[0].isdigit() else ""
    return [
        sp(4),
        HR(C_ACCENT, 2.5, 4),
        Paragraph(txt, S["h1"]),
        HR(C_BORDER, 0.4, 2),
        sp(2),
    ]

def h2(txt):
    return [sp(4), Paragraph(txt, S["h2"]), sp(2)]

def h3(txt):
    return [sp(2), Paragraph(txt, S["h3"]), sp(1)]

def body(txt):
    return Paragraph(txt, S["body"])

def bold(txt):
    return Paragraph(txt, S["body_bold"])

def bullet_list(items):
    out = []
    for item in items:
        out.append(Paragraph(f"• &nbsp; {item}", S["bullet"]))
    return out

def tip_box(txt, kind="tip"):
    icon  = "💡 TIP:" if kind == "tip" else ("⚠️  NOTE:" if kind == "note" else "🔴 WARNING:")
    color = HexColor("#D1FAE5") if kind == "tip" else (HexColor("#FEF3C7") if kind == "note" else HexColor("#FEE2E2"))
    border= HexColor("#10B981") if kind == "tip" else (C_YELLOW if kind == "note" else C_RED)
    data = [[Paragraph(f"<b>{icon}</b> {txt}", S["tip"])]]
    t = Table(data, colWidths=[14.5*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), color),
        ("LEFTPADDING",  (0,0), (-1,-1), 10),
        ("RIGHTPADDING", (0,0), (-1,-1), 10),
        ("TOPPADDING",   (0,0), (-1,-1), 8),
        ("BOTTOMPADDING",(0,0), (-1,-1), 8),
        ("LINEAFTER",    (0,0), (0,-1), 4, border),
        ("ROWBACKGROUNDS",(0,0),(-1,-1),[color]),
    ]))
    return [sp(4), t, sp(4)]

def code_block(label, code_lines):
    out = [Paragraph(label, S["code_label"])]
    code_str = "\n".join(code_lines)
    # escape XML chars
    code_str = code_str.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
    lines = code_str.split("\n")
    rows = [[Paragraph(ln if ln else " ", S["code"])] for ln in lines]
    t = Table(rows, colWidths=[14.5*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND",   (0,0),(-1,-1), C_CARD),
        ("LEFTPADDING",  (0,0),(-1,-1), 10),
        ("RIGHTPADDING", (0,0),(-1,-1), 10),
        ("TOPPADDING",   (0,0),(-1,-1), 1),
        ("BOTTOMPADDING",(0,0),(-1,-1), 1),
        ("ROUNDEDCORNERS",(0,0),(-1,-1), 4),
    ]))
    out.append(t)
    out.append(sp(4))
    return out

def section_badge(txt):
    data = [[Paragraph(txt, S["cover_badge"])]]
    t = Table(data, colWidths=[4*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND",  (0,0),(-1,-1), HexColor("#ECFDF5")),
        ("LINEABOVE",   (0,0),(-1,0), 1, C_ACCENT),
        ("LINEBELOW",   (0,0),(-1,-1),1, C_ACCENT),
        ("LEFTPADDING", (0,0),(-1,-1), 8),
        ("RIGHTPADDING",(0,0),(-1,-1), 8),
        ("TOPPADDING",  (0,0),(-1,-1), 4),
        ("BOTTOMPADDING",(0,0),(-1,-1),4),
    ]))
    return [t, sp(4)]

def interview_q(q, a):
    return [
        Paragraph(f"Q: {q}", S["interview_q"]),
        Paragraph(f"A: {a}", S["interview_a"]),
        sp(2),
    ]

# ── Page callbacks ─────────────────────────────────────────────────────────────
def on_page(canvas, doc):
    pn = doc.page
    canvas.saveState()
    # footer line
    canvas.setStrokeColor(C_BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(2*cm, 1.5*cm, PAGE_W - 2*cm, 1.5*cm)
    # footer text
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(C_MUTED)
    canvas.drawString(2*cm, 1.1*cm, "Express.js — Complete Beginner's Guide")
    canvas.drawRightString(PAGE_W - 2*cm, 1.1*cm, f"Page {pn}")
    canvas.restoreState()

def on_first_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(C_BG)
    canvas.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    # Green accent strip
    canvas.setFillColor(C_ACCENT)
    canvas.rect(0, PAGE_H - 6*mm, PAGE_W, 6*mm, fill=1, stroke=0)
    canvas.setFillColor(C_ACCENT)
    canvas.rect(0, 0, PAGE_W, 6*mm, fill=1, stroke=0)
    canvas.restoreState()

# ══════════════════════════════════════════════════════════════════════════════
# CONTENT BUILDER
# ══════════════════════════════════════════════════════════════════════════════
def build_content():
    story = []

    # ── COVER PAGE ────────────────────────────────────────────────────────────
    story.append(Spacer(1, 3*cm))

    # Big icon-like text
    cover_icon = ParagraphStyle("ci", fontName="Helvetica-Bold", fontSize=72,
        textColor=C_ACCENT, alignment=TA_CENTER)
    story.append(Paragraph("{ }", cover_icon))
    story.append(Spacer(1, 0.5*cm))

    story.append(Paragraph("Express.js", S["cover_title"]))
    story.append(Paragraph("Complete Beginner's Guide", S["cover_sub"]))
    story.append(Spacer(1, 0.6*cm))
    story.append(Paragraph("For MERN Stack Developers", S["cover_badge"]))
    story.append(Spacer(1, 1.5*cm))

    # Info table on cover
    info_style = ParagraphStyle("info", fontName="Helvetica", fontSize=11,
        textColor=HexColor("#94A3B8"), alignment=TA_CENTER)
    info_bold  = ParagraphStyle("infob", fontName="Helvetica-Bold", fontSize=11,
        textColor=white, alignment=TA_CENTER)

    cover_data = [
        [Paragraph("Topics Covered", info_style), Paragraph("Level", info_style), Paragraph("Stack", info_style)],
        [Paragraph("15+", info_bold),             Paragraph("Beginner → Intermediate", info_bold), Paragraph("Node.js / Express / REST", info_bold)],
    ]
    cover_t = Table(cover_data, colWidths=[5*cm, 6*cm, 5*cm])
    cover_t.setStyle(TableStyle([
        ("TEXTCOLOR",    (0,0),(-1,-1), white),
        ("BACKGROUND",   (0,0),(-1,0), C_CARD),
        ("BACKGROUND",   (0,1),(-1,-1), HexColor("#1E293B")),
        ("LINEABOVE",    (0,0),(-1,0), 1, C_BORDER),
        ("LINEBELOW",    (0,-1),(-1,-1), 1, C_BORDER),
        ("ALIGN",        (0,0),(-1,-1), "CENTER"),
        ("VALIGN",       (0,0),(-1,-1), "MIDDLE"),
        ("TOPPADDING",   (0,0),(-1,-1), 10),
        ("BOTTOMPADDING",(0,0),(-1,-1), 10),
    ]))
    story.append(cover_t)
    story.append(Spacer(1, 1.5*cm))

    topics_list = [
        "What is Express.js & Why Use It",
        "Installation & Project Structure",
        "Express Toolkit: Nodemon, Morgan, CORS, Helmet, Multer…",
        "Routing & Middleware",
        "REST APIs & Request-Response Cycle",
        "Error Handling & Best Practices",
        "Interview Questions",
        "Full CRUD Application",
    ]
    topic_style = ParagraphStyle("tp", fontName="Helvetica", fontSize=10,
        textColor=HexColor("#CBD5E1"), alignment=TA_CENTER, leading=18)
    story.append(Paragraph("  ·  ".join(topics_list[:4]), topic_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("  ·  ".join(topics_list[4:]), topic_style))

    story.append(PageBreak())

    # ── TABLE OF CONTENTS ─────────────────────────────────────────────────────
    story += h1("Table of Contents")
    toc_entries = [
        ("1.", "What is Express.js?"),
        ("2.", "Why Use Express.js?"),
        ("3.", "Features of Express.js"),
        ("4.", "How Express.js Works"),
        ("5.", "Request-Response Cycle"),
        ("6.", "Installation & Setup"),
        ("7.", "Project Structure"),
        ("8.", "Express Toolkit (Tools & Middleware)"),
        ("   8.1", "Express Generator"),
        ("   8.2", "Nodemon"),
        ("   8.3", "Morgan"),
        ("   8.4", "CORS"),
        ("   8.5", "Helmet"),
        ("   8.6", "Body-Parser / express.json"),
        ("   8.7", "dotenv"),
        ("   8.8", "Multer"),
        ("   8.9", "Express Router"),
        ("9.", "Routing"),
        ("10.", "Middleware"),
        ("11.", "REST APIs"),
        ("12.", "Error Handling"),
        ("13.", "Best Practices"),
        ("14.", "Interview Questions"),
        ("15.", "Complete CRUD Application"),
    ]
    for num, title in toc_entries:
        style = S["toc_h"] if not num.startswith("   ") else S["toc_item"]
        story.append(Paragraph(f"{num}&nbsp;&nbsp;&nbsp;{title}", style))
    story.append(PageBreak())

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 1 — What is Express.js?
    # ══════════════════════════════════════════════════════════════════════════
    story += h1("1. What is Express.js?")
    story.append(body(
        "Express.js (often just called <b>Express</b>) is a <b>fast, minimal, and flexible "
        "web application framework for Node.js</b>. Think of it as a set of tools that makes "
        "building websites and APIs with Node.js much easier and faster."
    ))
    story.append(sp(4))
    story.append(body(
        "Without Express, writing a web server in Node.js requires a lot of repetitive, "
        "low-level code. Express handles the hard parts for you — like reading HTTP requests, "
        "sending responses, and routing URLs — so you can focus on building features."
    ))
    story += tip_box(
        "Analogy: Imagine Node.js as the raw engine of a car and Express.js as the steering "
        "wheel, pedals, and dashboard. You can drive with just the engine, but it's very hard. "
        "Express gives you the controls!", "tip"
    )
    story += h2("Simple Terms Summary")
    story += bullet_list([
        "<b>Node.js</b> = JavaScript runtime (lets JS run on server)",
        "<b>Express.js</b> = Framework built on top of Node.js",
        "<b>Framework</b> = A ready-made toolkit that follows a structure",
        "Express is used to handle <b>HTTP requests</b> (GET, POST, PUT, DELETE)",
        "It powers the <b>backend</b> in the MERN Stack (M-E-R-N)",
    ])

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 2 — Why Use Express?
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("2. Why Use Express.js?")
    story.append(body(
        "Node.js alone can build servers, but writing one without Express is verbose and "
        "error-prone. Express provides a clean, simple layer on top."
    ))
    comparison = [
        [Paragraph("<b>Pure Node.js (Hard way)</b>", S["body_bold"]),
         Paragraph("<b>With Express.js (Easy way)</b>", S["body_bold"])],
        [Paragraph("Need to manually parse URLs", S["body"]),
         Paragraph("Express routes match URLs automatically", S["body"])],
        [Paragraph("Manual request body parsing", S["body"]),
         Paragraph("express.json() does it in one line", S["body"])],
        [Paragraph("Complex error handling code", S["body"]),
         Paragraph("Built-in error middleware", S["body"])],
        [Paragraph("No built-in routing system", S["body"]),
         Paragraph("Powerful, modular routing", S["body"])],
        [Paragraph("More boilerplate code", S["body"]),
         Paragraph("Minimal, clean syntax", S["body"])],
    ]
    comp_table = Table(comparison, colWidths=[7.2*cm, 7.3*cm])
    comp_table.setStyle(TableStyle([
        ("BACKGROUND",  (0,0),(-1,0), C_BG),
        ("TEXTCOLOR",   (0,0),(-1,0), white),
        ("BACKGROUND",  (0,1),(-1,-1), C_INLINE),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[C_INLINE, white]),
        ("GRID",        (0,0),(-1,-1), 0.5, C_BORDER),
        ("LEFTPADDING", (0,0),(-1,-1), 10),
        ("RIGHTPADDING",(0,0),(-1,-1), 10),
        ("TOPPADDING",  (0,0),(-1,-1), 7),
        ("BOTTOMPADDING",(0,0),(-1,-1),7),
        ("VALIGN",      (0,0),(-1,-1), "MIDDLE"),
    ]))
    story.append(comp_table)
    story.append(sp(8))

    story += h2("Key Reasons to Use Express")
    story += bullet_list([
        "<b>Minimal & Lightweight:</b> Doesn't force a specific structure",
        "<b>Fast:</b> Very little overhead on top of Node.js",
        "<b>Huge Ecosystem:</b> Thousands of npm middleware packages",
        "<b>Great for REST APIs:</b> The industry standard for Node.js APIs",
        "<b>Easy to Learn:</b> Simple API that beginners can pick up quickly",
        "<b>Active Community:</b> Well-documented, widely used in production",
    ])

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 3 — Features
    # ══════════════════════════════════════════════════════════════════════════
    story += h1("3. Features of Express.js")
    features = [
        ("Routing", "Define what happens when a user visits a specific URL (e.g., /home, /api/users)"),
        ("Middleware", "Functions that run between receiving a request and sending a response"),
        ("Template Engines", "Render dynamic HTML using EJS, Pug, or Handlebars"),
        ("Static Files", "Serve CSS, images, and JS files easily"),
        ("Error Handling", "Centralized error handling with special middleware"),
        ("Request Parsing", "Easily read request body data (JSON, form data, files)"),
        ("HTTP Utilities", "Simple methods to set headers, status codes, and cookies"),
        ("Modular Router", "Split routes into separate files for clean code organization"),
    ]
    feat_data = [[Paragraph(f"<b>{f}</b>", S["body_bold"]), Paragraph(d, S["body"])] for f, d in features]
    feat_table = Table(feat_data, colWidths=[4.5*cm, 10*cm])
    feat_table.setStyle(TableStyle([
        ("ROWBACKGROUNDS",(0,0),(-1,-1),[HexColor("#F8FAFC"), white]),
        ("GRID",        (0,0),(-1,-1), 0.4, C_BORDER),
        ("LEFTPADDING", (0,0),(-1,-1), 10),
        ("RIGHTPADDING",(0,0),(-1,-1), 10),
        ("TOPPADDING",  (0,0),(-1,-1), 8),
        ("BOTTOMPADDING",(0,0),(-1,-1),8),
        ("VALIGN",      (0,0),(-1,-1), "TOP"),
        ("BACKGROUND",  (0,0),(0,-1), HexColor("#EFF6FF")),
    ]))
    story.append(feat_table)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 4 — How Express Works
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("4. How Express.js Works")
    story.append(body(
        "Express works by listening for HTTP requests on a specific port and then deciding "
        "what to do with each request based on its <b>method</b> (GET, POST, etc.) and "
        "<b>URL path</b> (/home, /api/users, etc.)."
    ))
    story += h2("The Basic Flow")
    story += bullet_list([
        "1. Client (browser / React app / Postman) sends an HTTP request",
        "2. Express receives the request",
        "3. Request passes through <b>middleware</b> functions (logging, auth, body parsing…)",
        "4. The matching <b>route handler</b> runs your business logic",
        "5. Express sends back an HTTP <b>response</b> (JSON, HTML, file…)",
    ])
    story += code_block("▶ Your first Express server (server.js)", [
        "// 1. Import express",
        "const express = require('express');",
        "",
        "// 2. Create an Express application",
        "const app = express();",
        "",
        "// 3. Define a PORT (the door number of your server)",
        "const PORT = 3000;",
        "",
        "// 4. Define a ROUTE — what happens when someone visits '/'",
        "app.get('/', (req, res) => {",
        "  // req = request  (what the client sent)",
        "  // res = response (what we send back)",
        "  res.send('Hello, World! Welcome to Express.js');",
        "});",
        "",
        "// 5. Start listening for requests",
        "app.listen(PORT, () => {",
        "  console.log(`Server running on http://localhost:${PORT}`);",
        "});",
    ])
    story += tip_box(
        "Run this with: node server.js — then open http://localhost:3000 in your browser.", "tip"
    )

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 5 — Request-Response Cycle
    # ══════════════════════════════════════════════════════════════════════════
    story += h1("5. Request-Response Cycle")
    story.append(body(
        "Every time a client communicates with your Express server, it goes through the "
        "<b>Request-Response Cycle</b>. Understanding this cycle is fundamental to building "
        "any web application."
    ))
    story += h2("Step-by-Step Cycle")
    steps = [
        ("Step 1 — Client Sends Request",
         "A browser, mobile app, or tool like Postman sends an HTTP request with a METHOD (GET/POST/…), URL path, headers, and optionally a body."),
        ("Step 2 — Express Receives It",
         "Express's built-in HTTP server receives the raw request and wraps it in a friendly req object."),
        ("Step 3 — Middleware Chain",
         "The request travels through middleware functions in order. Each middleware can read/modify the request or response, then call next() to continue."),
        ("Step 4 — Route Match",
         "Express finds the first route that matches the method + path. The route handler function runs your logic."),
        ("Step 5 — Response Sent",
         "You call res.send(), res.json(), or res.render() to send a response back. The cycle ends."),
    ]
    for title, desc in steps:
        story += h3(title)
        story.append(body(desc))

    story += code_block("▶ Inspecting req and res objects", [
        "app.get('/inspect', (req, res) => {",
        "  console.log('METHOD:', req.method);      // GET",
        "  console.log('URL:', req.url);             // /inspect",
        "  console.log('HEADERS:', req.headers);     // { host: ..., ... }",
        "  console.log('QUERY:', req.query);         // ?name=ali → { name: 'ali' }",
        "  console.log('PARAMS:', req.params);       // URL params like /users/:id",
        "  console.log('BODY:', req.body);           // POST body data",
        "",
        "  // Send back info as JSON",
        "  res.status(200).json({",
        "    message: 'Cycle complete!',",
        "    method: req.method,",
        "    path: req.path",
        "  });",
        "});",
    ])

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 6 — Installation
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("6. Installation & Setup")
    story.append(body(
        "Before installing Express, make sure you have <b>Node.js</b> and <b>npm</b> installed. "
        "You can download them from nodejs.org. npm (Node Package Manager) comes with Node.js."
    ))
    story += h2("Step-by-Step Installation")
    install_steps = [
        ("Check Node.js & npm", [
            "node --version   # Should show v18.x or higher",
            "npm --version    # Should show 8.x or higher",
        ]),
        ("Create a new project folder", [
            "mkdir my-express-app",
            "cd my-express-app",
        ]),
        ("Initialize npm (creates package.json)", [
            "npm init -y",
            "# -y means 'yes to all defaults' — creates package.json",
        ]),
        ("Install Express", [
            "npm install express",
            "# This downloads Express into node_modules/",
            "# and adds it to package.json dependencies",
        ]),
        ("Create server.js and run", [
            "# Create your file, then:",
            "node server.js",
        ]),
    ]
    for step, cmds in install_steps:
        story += h3(step)
        story += code_block("Terminal", cmds)

    story += h2("Understanding package.json")
    story += code_block("▶ package.json — your project's config file", [
        "{",
        '  "name": "my-express-app",',
        '  "version": "1.0.0",',
        '  "description": "My first Express app",',
        '  "main": "server.js",',
        '  "scripts": {',
        '    "start": "node server.js",',
        '    "dev": "nodemon server.js"   // we add this later',
        "  },",
        '  "dependencies": {',
        '    "express": "^4.18.2"         // installed via npm install express',
        "  }",
        "}",
    ])

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 7 — Project Structure
    # ══════════════════════════════════════════════════════════════════════════
    story += h1("7. Project Structure")
    story.append(body(
        "A well-organized project is easier to maintain. Here is the recommended structure "
        "for a beginner-to-intermediate Express project:"
    ))
    story += code_block("▶ Recommended folder structure", [
        "my-express-app/",
        "├── node_modules/         # Auto-generated: all npm packages",
        "├── src/",
        "│   ├── routes/           # Route files (users.js, products.js…)",
        "│   ├── controllers/      # Business logic functions",
        "│   ├── models/           # Database models (Mongoose schemas)",
        "│   ├── middleware/        # Custom middleware functions",
        "│   └── config/           # DB config, env config",
        "├── public/               # Static files (images, CSS, client JS)",
        "├── uploads/              # File uploads (Multer destination)",
        "├── .env                  # Environment variables (secret!)",
        "├── .gitignore            # Files to exclude from git",
        "├── package.json          # Project metadata & dependencies",
        "└── server.js             # Entry point — starts the app",
    ])
    story += tip_box(
        "Start simple: just server.js and routes/ folder. Add more structure as your app grows.", "tip"
    )

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 8 — Express Toolkit
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("8. Express Toolkit (Tools & Middleware)")
    story.append(body(
        "The Express ecosystem has many useful packages. Here are the most important ones "
        "every Express developer should know:"
    ))

    # 8.1 Express Generator
    story += h2("8.1 Express Generator")
    story.append(body(
        "A CLI tool that scaffolds a complete Express project structure for you instantly."
    ))
    story += code_block("▶ Installing and using Express Generator", [
        "# Install globally (once)",
        "npm install -g express-generator",
        "",
        "# Generate a new project",
        "express my-app",
        "cd my-app",
        "npm install",
        "npm start",
        "",
        "# Generates: app.js, routes/, views/, public/, bin/www",
    ])
    story += tip_box(
        "Express Generator is great for quickly starting a new project, but for learning, "
        "building from scratch is better so you understand every file.", "note"
    )

    # 8.2 Nodemon
    story += h2("8.2 Nodemon — Auto-Restart on File Changes")
    story.append(body(
        "Normally, every time you change your code, you must stop and restart the server manually. "
        "<b>Nodemon</b> watches your files and automatically restarts whenever you save a change."
    ))
    story += code_block("▶ Installing and using Nodemon", [
        "# Install as dev dependency (only needed during development)",
        "npm install --save-dev nodemon",
        "",
        "# Add to package.json scripts:",
        '"scripts": {',
        '  "dev": "nodemon server.js"',
        "}",
        "",
        "# Run in development mode",
        "npm run dev",
        "",
        "# Now save any file → server restarts automatically!",
    ])

    # 8.3 Morgan
    story += h2("8.3 Morgan — HTTP Request Logger")
    story.append(body(
        "Morgan logs every HTTP request to the console. It's like having a security camera "
        "for your server — you can see who's requesting what, when, and how fast it responded."
    ))
    story += code_block("▶ Using Morgan", [
        "npm install morgan",
        "",
        "// In server.js:",
        "const morgan = require('morgan');",
        "",
        "// 'dev' format: METHOD URL STATUS RESPONSE-TIME",
        "app.use(morgan('dev'));",
        "",
        "// Console output example:",
        "// GET /api/users 200 3.456 ms",
        "// POST /api/users 201 12.123 ms",
        "// GET /api/users/999 404 1.234 ms",
        "",
        "// Other formats: 'combined' (Apache-style), 'tiny', 'short'",
        "app.use(morgan('combined')); // More detailed logs",
    ])

    # 8.4 CORS
    story += h2("8.4 CORS — Cross-Origin Resource Sharing")
    story.append(body(
        "<b>CORS</b> is a security feature of browsers that blocks requests from a different "
        "domain. For example, your React app on port 3000 trying to call your Express API on "
        "port 5000 will be blocked by default. The cors package fixes this."
    ))
    story += code_block("▶ Using CORS", [
        "npm install cors",
        "",
        "const cors = require('cors');",
        "",
        "// Allow ALL origins (easy but less secure — fine for development)",
        "app.use(cors());",
        "",
        "// Allow SPECIFIC origin (for production)",
        "app.use(cors({",
        "  origin: 'http://localhost:3000', // Your React app URL",
        "  methods: ['GET', 'POST', 'PUT', 'DELETE'],",
        "  allowedHeaders: ['Content-Type', 'Authorization']",
        "}));",
        "",
        "// Allow multiple origins",
        "const allowedOrigins = ['http://localhost:3000', 'https://myapp.com'];",
        "app.use(cors({",
        "  origin: (origin, callback) => {",
        "    if (allowedOrigins.includes(origin) || !origin) {",
        "      callback(null, true);",
        "    } else {",
        "      callback(new Error('Not allowed by CORS'));",
        "    }",
        "  }",
        "}));",
    ])

    # 8.5 Helmet
    story.append(PageBreak())
    story += h2("8.5 Helmet — Security HTTP Headers")
    story.append(body(
        "Helmet sets secure HTTP headers to protect your app from common attacks like "
        "XSS (Cross-Site Scripting), clickjacking, and more. One line of code, lots of protection."
    ))
    story += code_block("▶ Using Helmet", [
        "npm install helmet",
        "",
        "const helmet = require('helmet');",
        "",
        "// Enable all default security headers (recommended)",
        "app.use(helmet());",
        "",
        "// Helmet sets these headers automatically:",
        "// Content-Security-Policy",
        "// X-DNS-Prefetch-Control",
        "// X-Frame-Options (prevents clickjacking)",
        "// X-XSS-Protection",
        "// X-Content-Type-Options",
        "// Strict-Transport-Security (HTTPS enforcement)",
    ])
    story += tip_box("Always use Helmet in production Express apps. It's a one-liner that prevents many common attacks.", "tip")

    # 8.6 Body-Parser / express.json
    story += h2("8.6 Body-Parser / express.json() & express.urlencoded()")
    story.append(body(
        "When a client sends data (like a login form or JSON from React), it arrives as raw "
        "bytes. <b>body-parser</b> (or the built-in Express methods) parse it so you can read "
        "it as a normal JavaScript object via req.body."
    ))
    story += code_block("▶ Parsing request bodies", [
        "// Modern Express (v4.16+) — Built-in, no extra install needed!",
        "",
        "// Parse JSON bodies: { 'Content-Type': 'application/json' }",
        "app.use(express.json());",
        "",
        "// Parse URL-encoded form data: { 'Content-Type': 'application/x-www-form-urlencoded' }",
        "app.use(express.urlencoded({ extended: true }));",
        "",
        "// Now you can read body in routes:",
        "app.post('/login', (req, res) => {",
        "  const { email, password } = req.body; // Works because of express.json()",
        "  console.log('Login attempt:', email);",
        "  res.json({ message: 'Received!', email });",
        "});",
        "",
        "// Old way (still works): npm install body-parser",
        "// const bodyParser = require('body-parser');",
        "// app.use(bodyParser.json());",
    ])

    # 8.7 dotenv
    story += h2("8.7 dotenv — Environment Variables")
    story.append(body(
        "Never hardcode secrets (passwords, API keys, database URLs) in your code. "
        "<b>dotenv</b> loads them from a <b>.env</b> file into process.env so they're kept "
        "secret and separate from your code."
    ))
    story += code_block("▶ .env file (NEVER commit to Git!)", [
        "PORT=5000",
        "MONGODB_URI=mongodb://localhost:27017/mydb",
        "JWT_SECRET=mysupersecretkey123",
        "NODE_ENV=development",
    ])
    story += code_block("▶ Using dotenv in server.js", [
        "npm install dotenv",
        "",
        "// Load .env at the very top of your entry file",
        "require('dotenv').config();",
        "",
        "// Now use process.env.VARIABLE_NAME",
        "const PORT = process.env.PORT || 3000;",
        "const DB_URI = process.env.MONGODB_URI;",
        "",
        "app.listen(PORT, () => {",
        "  console.log(`Server on port ${PORT}`);",
        "});",
    ])
    story += code_block("▶ .gitignore — exclude .env from git", [
        "node_modules/",
        ".env",
        "uploads/",
        "*.log",
    ])

    # 8.8 Multer
    story.append(PageBreak())
    story += h2("8.8 Multer — File Uploads")
    story.append(body(
        "Multer is middleware for handling <b>multipart/form-data</b> — the format used for "
        "file uploads. It saves uploaded files to disk or memory."
    ))
    story += code_block("▶ Using Multer for file uploads", [
        "npm install multer",
        "",
        "const multer = require('multer');",
        "const path = require('path');",
        "",
        "// ── Configure where/how to store files ──",
        "const storage = multer.diskStorage({",
        "  destination: (req, file, cb) => {",
        "    cb(null, 'uploads/');  // Save to uploads/ folder",
        "  },",
        "  filename: (req, file, cb) => {",
        "    // Create unique filename: timestamp + original name",
        "    const uniqueName = Date.now() + '-' + file.originalname;",
        "    cb(null, uniqueName);",
        "  }",
        "});",
        "",
        "// ── File filter (only images) ──",
        "const fileFilter = (req, file, cb) => {",
        "  const allowed = /jpeg|jpg|png|gif/;",
        "  const ext = allowed.test(path.extname(file.originalname).toLowerCase());",
        "  if (ext) cb(null, true);  // Accept file",
        "  else cb(new Error('Images only!'), false); // Reject",
        "};",
        "",
        "const upload = multer({ storage, fileFilter, limits: { fileSize: 5 * 1024 * 1024 } }); // 5MB",
        "",
        "// ── Route using Multer ──",
        "app.post('/upload', upload.single('avatar'), (req, res) => {",
        "  // req.file = the uploaded file info",
        "  // req.body = other form fields",
        "  res.json({",
        "    message: 'File uploaded!',",
        "    filename: req.file.filename,",
        "    path: req.file.path",
        "  });",
        "});",
    ])

    # 8.9 Express Router
    story += h2("8.9 Express Router — Modular Routing")
    story.append(body(
        "As your app grows, putting all routes in server.js becomes messy. <b>Express Router</b> "
        "lets you create separate route files and mount them on a path."
    ))
    story += code_block("▶ routes/users.js — User routes module", [
        "const express = require('express');",
        "const router = express.Router(); // Create a mini app",
        "",
        "// These routes are relative to wherever this router is mounted",
        "router.get('/', (req, res) => {",
        "  res.json({ message: 'Get all users' });",
        "});",
        "",
        "router.get('/:id', (req, res) => {",
        "  res.json({ message: `Get user ${req.params.id}` });",
        "});",
        "",
        "router.post('/', (req, res) => {",
        "  res.json({ message: 'Create user', data: req.body });",
        "});",
        "",
        "module.exports = router; // Export the router",
    ])
    story += code_block("▶ server.js — Mount routers", [
        "const userRoutes = require('./routes/users');",
        "const productRoutes = require('./routes/products');",
        "",
        "// Mount routers at a base path",
        "app.use('/api/users', userRoutes);    // /api/users, /api/users/:id",
        "app.use('/api/products', productRoutes);",
        "",
        "// Now requests to /api/users/* go to userRoutes",
        "// Requests to /api/products/* go to productRoutes",
    ])

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 9 — Routing
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("9. Routing")
    story.append(body(
        "Routing determines how your application responds to client requests to specific "
        "endpoints (URL paths) with specific HTTP methods."
    ))
    story += h2("HTTP Methods")
    methods = [
        ("GET",    "Retrieve data (read only)",                 "app.get('/users', handler)"),
        ("POST",   "Send/create new data",                      "app.post('/users', handler)"),
        ("PUT",    "Replace/update existing data (whole doc)",  "app.put('/users/:id', handler)"),
        ("PATCH",  "Partially update existing data",            "app.patch('/users/:id', handler)"),
        ("DELETE", "Remove data",                               "app.delete('/users/:id', handler)"),
    ]
    method_data = [
        [Paragraph("<b>Method</b>", S["body_bold"]),
         Paragraph("<b>Purpose</b>", S["body_bold"]),
         Paragraph("<b>Express Syntax</b>", S["body_bold"])],
    ] + [
        [Paragraph(f"<b>{m}</b>", S["body_bold"]), Paragraph(p, S["body"]), Paragraph(f"<font name='Courier'>{s}</font>", S["body"])]
        for m, p, s in methods
    ]
    mt = Table(method_data, colWidths=[2.5*cm, 5.5*cm, 6.5*cm])
    mt.setStyle(TableStyle([
        ("BACKGROUND",   (0,0),(-1,0), C_BG),
        ("TEXTCOLOR",    (0,0),(-1,0), white),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[HexColor("#F8FAFC"), white]),
        ("GRID",         (0,0),(-1,-1), 0.4, C_BORDER),
        ("LEFTPADDING",  (0,0),(-1,-1), 8),
        ("RIGHTPADDING", (0,0),(-1,-1), 8),
        ("TOPPADDING",   (0,0),(-1,-1), 7),
        ("BOTTOMPADDING",(0,0),(-1,-1),7),
    ]))
    story.append(mt)
    story.append(sp(8))

    story += h2("Route Parameters, Query Strings & Request Body")
    story += code_block("▶ All types of route data", [
        "// 1. ROUTE PARAMETERS — part of the URL path",
        "//    URL: GET /users/42",
        "app.get('/users/:id', (req, res) => {",
        "  const id = req.params.id;  // '42'",
        "  res.json({ userId: id });",
        "});",
        "",
        "// 2. MULTIPLE PARAMS",
        "//    URL: GET /posts/2024/express-tutorial",
        "app.get('/posts/:year/:slug', (req, res) => {",
        "  const { year, slug } = req.params;",
        "  res.json({ year, slug });",
        "});",
        "",
        "// 3. QUERY STRINGS — after the ? in URL",
        "//    URL: GET /search?q=express&page=2&limit=10",
        "app.get('/search', (req, res) => {",
        "  const { q, page = 1, limit = 10 } = req.query;",
        "  res.json({ searchTerm: q, page, limit });",
        "});",
        "",
        "// 4. REQUEST BODY — data sent in POST/PUT body",
        "//    POST /users with JSON body",
        "app.post('/users', (req, res) => {",
        "  const { name, email, age } = req.body;",
        "  res.status(201).json({ message: 'Created!', user: { name, email, age } });",
        "});",
    ])

    story += h2("Route Chaining with app.route()")
    story += code_block("▶ Cleaner way to define multiple methods on same path", [
        "// Instead of this (repetitive):",
        "// app.get('/users/:id', getUser);",
        "// app.put('/users/:id', updateUser);",
        "// app.delete('/users/:id', deleteUser);",
        "",
        "// Use app.route() — much cleaner!",
        "app.route('/users/:id')",
        "  .get((req, res) => {",
        "    res.json({ message: `Get user ${req.params.id}` });",
        "  })",
        "  .put((req, res) => {",
        "    res.json({ message: `Update user ${req.params.id}`, data: req.body });",
        "  })",
        "  .delete((req, res) => {",
        "    res.json({ message: `Delete user ${req.params.id}` });",
        "  });",
    ])

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 10 — Middleware
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("10. Middleware")
    story.append(body(
        "Middleware is any function that has access to the <b>request (req)</b>, "
        "<b>response (res)</b>, and the <b>next()</b> function. Middleware functions run "
        "in order between receiving a request and sending a response."
    ))
    story += tip_box(
        "Think of middleware like a series of checkpoints at an airport: Security → Passport Control → Boarding Gate. "
        "Each checkpoint can inspect/modify you, and then pass you to the next.", "tip"
    )
    story += h2("Middleware Function Signature")
    story += code_block("▶ Basic middleware structure", [
        "// Every middleware has this signature:",
        "(req, res, next) => {",
        "  // 1. Do something with req or res",
        "  // 2. Either end the request OR call next()",
        "  next(); // Pass control to the next middleware/route",
        "}",
        "",
        "// If you don't call next() and don't send a response,",
        "// the request will hang forever — always do one or the other!",
    ])

    story += h2("Types of Middleware")
    mw_types = [
        ("Application-level", "app.use(fn) — runs on every request or specific paths"),
        ("Router-level",      "router.use(fn) — runs on routes in a specific router"),
        ("Error-handling",    "function(err, req, res, next) — 4 parameters, handles errors"),
        ("Built-in",          "express.json(), express.static(), express.urlencoded()"),
        ("Third-party",       "morgan, cors, helmet, multer — installed via npm"),
    ]
    for name, desc in mw_types:
        story.append(Paragraph(f"<b>• {name}:</b> {desc}", S["bullet"]))
    story.append(sp(6))

    story += code_block("▶ Application-level middleware examples", [
        "const express = require('express');",
        "const app = express();",
        "",
        "// ── Built-in middleware ──",
        "app.use(express.json());          // Parse JSON bodies",
        "app.use(express.static('public')); // Serve static files",
        "",
        "// ── Custom logging middleware ──",
        "const requestLogger = (req, res, next) => {",
        "  const time = new Date().toISOString();",
        "  console.log(`[${time}] ${req.method} ${req.url}`);",
        "  next(); // MUST call next() to continue",
        "};",
        "app.use(requestLogger); // Register for ALL routes",
        "",
        "// ── Path-specific middleware ──",
        "const authCheck = (req, res, next) => {",
        "  const token = req.headers['authorization'];",
        "  if (!token) {",
        "    return res.status(401).json({ error: 'No token provided' });",
        "  }",
        "  // Token valid — proceed",
        "  next();",
        "};",
        "app.use('/api/protected', authCheck); // Only on /api/protected/*",
        "",
        "// ── Multiple middleware on one route ──",
        "const validate = (req, res, next) => {",
        "  if (!req.body.email) {",
        "    return res.status(400).json({ error: 'Email required' });",
        "  }",
        "  next();",
        "};",
        "",
        "app.post('/register', validate, authCheck, (req, res) => {",
        "  res.json({ message: 'Registered!' });",
        "});",
    ])

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 11 — REST APIs
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("11. REST APIs")
    story.append(body(
        "<b>REST</b> (Representational State Transfer) is a set of rules/conventions for "
        "building APIs. A <b>RESTful API</b> uses HTTP methods and URLs to perform operations "
        "on <b>resources</b> (data like users, products, posts)."
    ))
    story += h2("REST Principles (Simple Version)")
    story += bullet_list([
        "<b>Stateless:</b> Each request contains all the info needed. Server doesn't remember previous requests.",
        "<b>Resource-based URLs:</b> URLs represent nouns (things), not actions",
        "<b>HTTP Methods as actions:</b> GET=read, POST=create, PUT/PATCH=update, DELETE=remove",
        "<b>Standard HTTP status codes:</b> 200=OK, 201=Created, 400=Bad Request, 404=Not Found, 500=Server Error",
        "<b>JSON responses:</b> Most modern REST APIs send/receive JSON",
    ])

    story += h2("REST URL Naming Conventions")
    rest_urls = [
        ("GET",    "/api/users",      "200 OK",      "Get all users"),
        ("POST",   "/api/users",      "201 Created", "Create a new user"),
        ("GET",    "/api/users/:id",  "200 OK",      "Get one user"),
        ("PUT",    "/api/users/:id",  "200 OK",      "Replace user"),
        ("PATCH",  "/api/users/:id",  "200 OK",      "Update user partially"),
        ("DELETE", "/api/users/:id",  "200 OK",      "Delete user"),
    ]
    url_data = [
        [Paragraph("<b>Method</b>", S["body_bold"]),
         Paragraph("<b>URL</b>", S["body_bold"]),
         Paragraph("<b>Success Code</b>", S["body_bold"]),
         Paragraph("<b>Description</b>", S["body_bold"])]
    ] + [
        [Paragraph(f"<font color='#00A86B'><b>{m}</b></font>", S["body"]),
         Paragraph(f"<font name='Courier'>{u}</font>", S["body"]),
         Paragraph(f"<font name='Courier'>{c}</font>", S["body"]),
         Paragraph(d, S["body"])]
        for m, u, c, d in rest_urls
    ]
    url_table = Table(url_data, colWidths=[2.2*cm, 4.5*cm, 3*cm, 4.8*cm])
    url_table.setStyle(TableStyle([
        ("BACKGROUND",  (0,0),(-1,0), C_BG),
        ("TEXTCOLOR",   (0,0),(-1,0), white),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[HexColor("#F8FAFC"), white]),
        ("GRID",        (0,0),(-1,-1), 0.4, C_BORDER),
        ("LEFTPADDING", (0,0),(-1,-1), 8),
        ("RIGHTPADDING",(0,0),(-1,-1), 8),
        ("TOPPADDING",  (0,0),(-1,-1), 7),
        ("BOTTOMPADDING",(0,0),(-1,-1),7),
    ]))
    story.append(url_table)
    story.append(sp(8))

    story += h2("HTTP Status Codes Reference")
    status_codes = [
        ("200 OK",                  "Request succeeded"),
        ("201 Created",             "Resource created successfully"),
        ("204 No Content",          "Success but no body returned (e.g., DELETE)"),
        ("400 Bad Request",         "Client sent invalid data"),
        ("401 Unauthorized",        "Authentication required"),
        ("403 Forbidden",           "Authenticated but not allowed"),
        ("404 Not Found",           "Resource doesn't exist"),
        ("409 Conflict",            "Conflict with current state (e.g., duplicate email)"),
        ("422 Unprocessable Entity","Validation error"),
        ("500 Internal Server Error","Something went wrong on the server"),
    ]
    sc_data = [
        [Paragraph("<b>Code</b>", S["body_bold"]), Paragraph("<b>Meaning</b>", S["body_bold"])]
    ] + [
        [Paragraph(f"<font name='Courier'><b>{c}</b></font>", S["body"]), Paragraph(m, S["body"])]
        for c, m in status_codes
    ]
    sc_table = Table(sc_data, colWidths=[5*cm, 9.5*cm])
    sc_table.setStyle(TableStyle([
        ("BACKGROUND",  (0,0),(-1,0), C_BG),
        ("TEXTCOLOR",   (0,0),(-1,0), white),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[HexColor("#F8FAFC"), white]),
        ("GRID",        (0,0),(-1,-1), 0.4, C_BORDER),
        ("LEFTPADDING", (0,0),(-1,-1), 8),
        ("RIGHTPADDING",(0,0),(-1,-1), 8),
        ("TOPPADDING",  (0,0),(-1,-1), 7),
        ("BOTTOMPADDING",(0,0),(-1,-1),7),
    ]))
    story.append(sc_table)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 12 — Error Handling
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("12. Error Handling")
    story.append(body(
        "Error handling in Express ensures your server doesn't crash and always sends a "
        "meaningful response to the client when something goes wrong."
    ))
    story += h2("Types of Errors")
    story += bullet_list([
        "<b>Operational errors:</b> Expected errors (invalid input, not found, auth failed)",
        "<b>Programming errors:</b> Bugs in your code (null reference, typo in variable name)",
        "<b>Async errors:</b> Errors in callbacks or Promises that must be caught",
    ])

    story += h2("Error Handling Middleware")
    story += code_block("▶ Error middleware — MUST have 4 parameters (err, req, res, next)", [
        "// This MUST be registered AFTER all other routes and middleware",
        "// Express knows it's an error handler because it has 4 params",
        "app.use((err, req, res, next) => {",
        "  // Log error for debugging",
        "  console.error('Error:', err.message);",
        "  console.error('Stack:', err.stack);",
        "",
        "  // Send appropriate response",
        "  const statusCode = err.statusCode || 500;",
        "  res.status(statusCode).json({",
        "    success: false,",
        "    error: err.message || 'Internal Server Error'",
        "  });",
        "});",
    ])

    story += code_block("▶ Throwing errors from routes", [
        "// Method 1: Pass error to next()",
        "app.get('/users/:id', async (req, res, next) => {",
        "  try {",
        "    const user = await User.findById(req.params.id);",
        "    if (!user) {",
        "      const err = new Error('User not found');",
        "      err.statusCode = 404;",
        "      return next(err); // Pass to error middleware",
        "    }",
        "    res.json(user);",
        "  } catch (err) {",
        "    next(err); // Pass any caught error to error middleware",
        "  }",
        "});",
        "",
        "// Method 2: Custom AppError class",
        "class AppError extends Error {",
        "  constructor(message, statusCode) {",
        "    super(message);",
        "    this.statusCode = statusCode;",
        "    this.isOperational = true;",
        "  }",
        "}",
        "",
        "// Usage:",
        "throw new AppError('Email already exists', 409);",
    ])

    story += code_block("▶ Async error wrapper (cleaner code)", [
        "// Helper to avoid try/catch in every async route",
        "const asyncHandler = (fn) => (req, res, next) => {",
        "  Promise.resolve(fn(req, res, next)).catch(next);",
        "};",
        "",
        "// Now your routes are clean!",
        "app.get('/users', asyncHandler(async (req, res) => {",
        "  const users = await User.find(); // If this throws, asyncHandler catches it",
        "  res.json(users);",
        "}));",
        "",
        "app.get('/users/:id', asyncHandler(async (req, res) => {",
        "  const user = await User.findById(req.params.id);",
        "  if (!user) throw new AppError('User not found', 404);",
        "  res.json(user);",
        "}));",
    ])

    story += h2("404 Handler — Catch Unmatched Routes")
    story += code_block("▶ Handle unknown routes gracefully", [
        "// Place this AFTER all routes, BEFORE error middleware",
        "app.use((req, res, next) => {",
        "  const err = new Error(`Route ${req.method} ${req.url} not found`);",
        "  err.statusCode = 404;",
        "  next(err);",
        "});",
        "",
        "// Then the error middleware handles it:",
        "app.use((err, req, res, next) => {",
        "  res.status(err.statusCode || 500).json({ error: err.message });",
        "});",
    ])

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 13 — Best Practices
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("13. Best Practices")
    practices = [
        ("1. Use Environment Variables",
         "Never hardcode secrets. Use dotenv and .env files. Add .env to .gitignore."),
        ("2. Use Helmet for Security",
         "Always add app.use(helmet()) in production to set secure HTTP headers."),
        ("3. Use CORS Properly",
         "Don't allow all origins in production. Specify exact allowed origins."),
        ("4. Validate & Sanitize Input",
         "Never trust user input. Use joi, express-validator, or zod to validate request data."),
        ("5. Use Async/Await + Error Handling",
         "Always wrap async routes in try/catch or use an asyncHandler wrapper."),
        ("6. Organize with Router",
         "Split routes into separate files. Keep server.js clean — only setup code."),
        ("7. Use Proper HTTP Status Codes",
         "Return correct status codes. 201 for created, 400 for bad input, 404 for not found, etc."),
        ("8. Always Return JSON for APIs",
         "Use res.json() not res.send() for API responses. Include success and data/error fields."),
        ("9. Log Everything in Development",
         "Use Morgan for HTTP logs. Use a logger like winston for production logging."),
        ("10. Handle Errors Centrally",
         "Use a single error handling middleware at the bottom of your app."),
        ("11. Rate Limiting",
         "Use express-rate-limit to prevent abuse: npm install express-rate-limit."),
        ("12. Use Nodemon in Dev",
         "Use npm run dev with nodemon so you don't restart manually on every change."),
    ]
    for title, desc in practices:
        story.append(Paragraph(f"<b>{title}</b>", S["body_bold"]))
        story.append(Paragraph(desc, S["body"]))
        story.append(sp(4))

    story += code_block("▶ Standard API response format (Best Practice)", [
        "// Success response helper",
        "const successResponse = (res, data, statusCode = 200, message = 'Success') => {",
        "  res.status(statusCode).json({",
        "    success: true,",
        "    message,",
        "    data",
        "  });",
        "};",
        "",
        "// Error response helper",
        "const errorResponse = (res, message, statusCode = 500) => {",
        "  res.status(statusCode).json({",
        "    success: false,",
        "    error: message",
        "  });",
        "};",
        "",
        "// Usage in routes:",
        "app.get('/users', async (req, res) => {",
        "  const users = await User.find();",
        "  successResponse(res, users, 200, 'Users fetched successfully');",
        "  // Response: { success: true, message: '...', data: [...] }",
        "});",
    ])

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 14 — Interview Questions
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("14. Interview Questions & Answers")
    story.append(body("These are commonly asked Express.js interview questions for beginner and mid-level roles:"))
    story.append(sp(6))

    qs = [
        ("What is Express.js and why is it used?",
         "Express.js is a minimal, flexible Node.js web framework. It simplifies building web servers and REST APIs by providing routing, middleware support, and HTTP utilities on top of Node.js's built-in http module."),
        ("What is middleware in Express?",
         "Middleware is a function with access to req, res, and next. It runs between receiving a request and sending a response. It can log, authenticate, parse data, or handle errors. It must call next() or end the request."),
        ("What is the difference between app.use() and app.get()?",
         "app.use() registers middleware for ALL HTTP methods and optionally a path prefix. app.get() registers a route handler ONLY for GET requests on an exact path."),
        ("How does Express handle errors?",
         "Express has a special error-handling middleware with 4 parameters: (err, req, res, next). You pass errors to it by calling next(err) from any route or middleware. It should be defined last."),
        ("What is the difference between req.params, req.query, and req.body?",
         "req.params: URL route parameters (/users/:id). req.query: Query string (?name=ali). req.body: Request body data (POST/PUT) — requires body-parsing middleware."),
        ("What is CORS and how do you handle it in Express?",
         "CORS (Cross-Origin Resource Sharing) is a browser security policy that blocks requests from different origins. You handle it with the cors npm package: app.use(cors()) for all, or with options for specific origins."),
        ("What is the difference between PUT and PATCH?",
         "PUT replaces the entire resource with new data (all fields required). PATCH partially updates a resource (only send fields you want to change)."),
        ("What is Express Router?",
         "Express Router is a mini Express app that lets you group related routes into a module. It helps organize code: you create a router, add routes to it, then mount it in the main app with app.use('/prefix', router)."),
        ("How do you serve static files in Express?",
         "Use the built-in middleware: app.use(express.static('public')). Files in the public/ folder are served at the root URL. E.g., public/logo.png is served at /logo.png."),
        ("What is the difference between synchronous and asynchronous error handling?",
         "Sync errors thrown in routes are caught by Express automatically. Async errors (in async functions) must be caught with try/catch and passed to next(err), or handled with a wrapper like asyncHandler."),
        ("What is Helmet and why use it?",
         "Helmet is an npm package that sets secure HTTP headers (X-Frame-Options, Content-Security-Policy, etc.) to protect against common attacks like XSS and clickjacking. Use: app.use(helmet())."),
        ("How do you validate request data in Express?",
         "Use validation libraries like Joi, express-validator, or Zod. They let you define schemas and validate req.body, req.params, and req.query before your route logic runs."),
        ("What is the order of middleware execution in Express?",
         "Middleware runs in the ORDER it is registered with app.use() or app.get(). Each middleware must call next() to pass control forward. Error middleware always runs last."),
        ("What does next() do in middleware?",
         "next() passes control to the next middleware or route handler. Without calling next(), the request stops there. Calling next(err) skips to error-handling middleware."),
        ("How do you implement rate limiting in Express?",
         "Use the express-rate-limit package. Create a limiter with windowMs and max options, then apply with app.use(limiter). It returns 429 Too Many Requests when the limit is exceeded."),
    ]
    for q, a in qs:
        story += interview_q(q, a)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 15 — CRUD Application
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("15. Complete CRUD Application")
    story.append(body(
        "This is a complete <b>in-memory CRUD (Create, Read, Update, Delete) API</b> for managing "
        "books. It demonstrates all concepts covered in this guide: routing, middleware, REST APIs, "
        "error handling, best practices, and Express Router. No database needed — data is stored "
        "in an array (perfect for learning)."
    ))
    story += h2("Project Structure")
    story += code_block("▶ CRUD app structure", [
        "books-api/",
        "├── src/",
        "│   ├── routes/",
        "│   │   └── books.js      # Book routes (router)",
        "│   ├── controllers/",
        "│   │   └── bookController.js  # Business logic",
        "│   └── middleware/",
        "│       └── validate.js   # Input validation",
        "├── .env",
        "├── package.json",
        "└── server.js             # Entry point",
    ])

    story.append(PageBreak())
    story += h2("server.js — Main Entry Point")
    story += code_block("▶ server.js", [
        "require('dotenv').config();                   // Load .env variables",
        "const express = require('express');",
        "const cors    = require('cors');",
        "const helmet  = require('helmet');",
        "const morgan  = require('morgan');",
        "",
        "const bookRoutes = require('./src/routes/books');",
        "",
        "const app  = express();",
        "const PORT = process.env.PORT || 5000;",
        "",
        "// ──────────────── Middleware ────────────────",
        "app.use(helmet());                            // Security headers",
        "app.use(cors());                              // Allow cross-origin requests",
        "app.use(morgan('dev'));                        // Request logging",
        "app.use(express.json());                      // Parse JSON bodies",
        "app.use(express.urlencoded({ extended: true })); // Parse form data",
        "",
        "// ──────────────── Routes ─────────────────────",
        "app.use('/api/books', bookRoutes);            // Mount book router",
        "",
        "// ──────────────── Health Check ───────────────",
        "app.get('/', (req, res) => {",
        "  res.json({ message: 'Books API is running!', version: '1.0.0' });",
        "});",
        "",
        "// ──────────────── 404 Handler ────────────────",
        "app.use((req, res, next) => {",
        "  const err = new Error(`Cannot ${req.method} ${req.url}`);",
        "  err.statusCode = 404;",
        "  next(err);",
        "});",
        "",
        "// ──────────────── Error Handler ──────────────",
        "app.use((err, req, res, next) => {",
        "  console.error(err.message);",
        "  res.status(err.statusCode || 500).json({",
        "    success: false,",
        "    error: err.message || 'Internal Server Error'",
        "  });",
        "});",
        "",
        "// ──────────────── Start Server ───────────────",
        "app.listen(PORT, () => {",
        "  console.log(`Books API running at http://localhost:${PORT}`);",
        "});",
    ])

    story += h2("src/controllers/bookController.js — Business Logic")
    story += code_block("▶ bookController.js", [
        "// In-memory 'database' — array of book objects",
        "let books = [",
        "  { id: 1, title: 'Clean Code',  author: 'Robert C. Martin', year: 2008, genre: 'Programming' },",
        "  { id: 2, title: 'The Pragmatic Programmer', author: 'Andrew Hunt', year: 1999, genre: 'Programming' },",
        "  { id: 3, title: 'You Don\\'t Know JS', author: 'Kyle Simpson', year: 2015, genre: 'JavaScript' },",
        "];",
        "let nextId = 4; // Auto-increment ID",
        "",
        "// ── GET all books — GET /api/books ──",
        "exports.getAllBooks = (req, res) => {",
        "  const { genre, author } = req.query;",
        "  let result = books;",
        "",
        "  // Optional filtering via query strings",
        "  if (genre)  result = result.filter(b => b.genre.toLowerCase()  === genre.toLowerCase());",
        "  if (author) result = result.filter(b => b.author.toLowerCase().includes(author.toLowerCase()));",
        "",
        "  res.json({ success: true, count: result.length, data: result });",
        "};",
        "",
        "// ── GET one book — GET /api/books/:id ──",
        "exports.getBookById = (req, res, next) => {",
        "  const id   = parseInt(req.params.id);",
        "  const book = books.find(b => b.id === id);",
        "",
        "  if (!book) {",
        "    const err = new Error(`Book with ID ${id} not found`);",
        "    err.statusCode = 404;",
        "    return next(err);",
        "  }",
        "",
        "  res.json({ success: true, data: book });",
        "};",
        "",
        "// ── CREATE book — POST /api/books ──",
        "exports.createBook = (req, res) => {",
        "  const { title, author, year, genre } = req.body;",
        "",
        "  const newBook = {",
        "    id: nextId++,",
        "    title,",
        "    author,",
        "    year: parseInt(year),",
        "    genre",
        "  };",
        "",
        "  books.push(newBook);",
        "",
        "  res.status(201).json({",
        "    success: true,",
        "    message: 'Book created successfully',",
        "    data: newBook",
        "  });",
        "};",
        "",
        "// ── UPDATE book — PUT /api/books/:id ──",
        "exports.updateBook = (req, res, next) => {",
        "  const id    = parseInt(req.params.id);",
        "  const index = books.findIndex(b => b.id === id);",
        "",
        "  if (index === -1) {",
        "    const err = new Error(`Book with ID ${id} not found`);",
        "    err.statusCode = 404;",
        "    return next(err);",
        "  }",
        "",
        "  // Replace book with new data (keep same ID)",
        "  books[index] = { id, ...req.body, year: parseInt(req.body.year) };",
        "",
        "  res.json({ success: true, message: 'Book updated', data: books[index] });",
        "};",
        "",
        "// ── PARTIAL UPDATE — PATCH /api/books/:id ──",
        "exports.patchBook = (req, res, next) => {",
        "  const id    = parseInt(req.params.id);",
        "  const index = books.findIndex(b => b.id === id);",
        "",
        "  if (index === -1) {",
        "    const err = new Error(`Book with ID ${id} not found`);",
        "    err.statusCode = 404;",
        "    return next(err);",
        "  }",
        "",
        "  // Merge existing book with only the provided fields",
        "  books[index] = { ...books[index], ...req.body };",
        "",
        "  res.json({ success: true, message: 'Book patched', data: books[index] });",
        "};",
        "",
        "// ── DELETE book — DELETE /api/books/:id ──",
        "exports.deleteBook = (req, res, next) => {",
        "  const id    = parseInt(req.params.id);",
        "  const index = books.findIndex(b => b.id === id);",
        "",
        "  if (index === -1) {",
        "    const err = new Error(`Book with ID ${id} not found`);",
        "    err.statusCode = 404;",
        "    return next(err);",
        "  }",
        "",
        "  const deleted = books.splice(index, 1)[0]; // Remove from array",
        "",
        "  res.json({ success: true, message: 'Book deleted', data: deleted });",
        "};",
    ])

    story.append(PageBreak())
    story += h2("src/middleware/validate.js — Input Validation")
    story += code_block("▶ validate.js", [
        "// Validation middleware for book creation/update",
        "exports.validateBook = (req, res, next) => {",
        "  const { title, author, year, genre } = req.body;",
        "  const errors = [];",
        "",
        "  // Check required fields",
        "  if (!title  || title.trim()  === '') errors.push('Title is required');",
        "  if (!author || author.trim() === '') errors.push('Author is required');",
        "  if (!genre  || genre.trim()  === '') errors.push('Genre is required');",
        "",
        "  // Validate year",
        "  if (!year) {",
        "    errors.push('Year is required');",
        "  } else {",
        "    const yr = parseInt(year);",
        "    if (isNaN(yr) || yr < 1000 || yr > new Date().getFullYear()) {",
        "      errors.push('Year must be a valid 4-digit year');",
        "    }",
        "  }",
        "",
        "  // If there are errors, stop and respond",
        "  if (errors.length > 0) {",
        "    return res.status(400).json({",
        "      success: false,",
        "      error: 'Validation failed',",
        "      details: errors",
        "    });",
        "  }",
        "",
        "  next(); // All valid — continue to controller",
        "};",
    ])

    story += h2("src/routes/books.js — Express Router")
    story += code_block("▶ books.js (router)", [
        "const express = require('express');",
        "const router  = express.Router();",
        "const ctrl    = require('../controllers/bookController');",
        "const { validateBook } = require('../middleware/validate');",
        "",
        "// GET  /api/books          — Get all books (supports ?genre= and ?author=)",
        "// GET  /api/books/:id      — Get one book by ID",
        "// POST /api/books          — Create a new book",
        "// PUT  /api/books/:id      — Replace a book (full update)",
        "// PATCH /api/books/:id     — Partially update a book",
        "// DELETE /api/books/:id    — Delete a book",
        "",
        "router.route('/')",
        "  .get(ctrl.getAllBooks)",
        "  .post(validateBook, ctrl.createBook); // validate THEN create",
        "",
        "router.route('/:id')",
        "  .get(ctrl.getBookById)",
        "  .put(validateBook, ctrl.updateBook)",
        "  .patch(ctrl.patchBook)",
        "  .delete(ctrl.deleteBook);",
        "",
        "module.exports = router;",
    ])

    story += h2("Testing the API with Postman / curl")
    story += code_block("▶ API test examples", [
        "# 1. GET all books",
        "GET http://localhost:5000/api/books",
        "",
        "# 2. GET books by genre",
        "GET http://localhost:5000/api/books?genre=JavaScript",
        "",
        "# 3. GET single book",
        "GET http://localhost:5000/api/books/1",
        "",
        "# 4. CREATE a book (POST with JSON body)",
        "POST http://localhost:5000/api/books",
        "Content-Type: application/json",
        "{",
        '  "title": "Eloquent JavaScript",',
        '  "author": "Marijn Haverbeke",',
        '  "year": 2018,',
        '  "genre": "JavaScript"',
        "}",
        "",
        "# 5. UPDATE a book (PUT)",
        "PUT http://localhost:5000/api/books/1",
        "Content-Type: application/json",
        "{",
        '  "title": "Clean Code Updated",',
        '  "author": "Robert C. Martin",',
        '  "year": 2023,',
        '  "genre": "Programming"',
        "}",
        "",
        "# 6. PARTIAL UPDATE (PATCH)",
        "PATCH http://localhost:5000/api/books/1",
        "Content-Type: application/json",
        '{ "year": 2024 }',
        "",
        "# 7. DELETE a book",
        "DELETE http://localhost:5000/api/books/2",
        "",
        "# 8. Test 404 (non-existent route)",
        "GET http://localhost:5000/api/nonexistent",
        "# Response: { success: false, error: 'Cannot GET /api/nonexistent' }",
    ])

    story += h2("Running the Application")
    story += code_block("▶ Setup and run", [
        "# 1. Create project and install packages",
        "mkdir books-api && cd books-api",
        "npm init -y",
        "npm install express cors helmet morgan dotenv",
        "npm install --save-dev nodemon",
        "",
        "# 2. Add to package.json scripts:",
        '"scripts": {',
        '  "start": "node server.js",',
        '  "dev":   "nodemon server.js"',
        "}",
        "",
        "# 3. Create .env file:",
        "PORT=5000",
        "NODE_ENV=development",
        "",
        "# 4. Create all the files from above",
        "",
        "# 5. Run in development mode",
        "npm run dev",
        "",
        "# 6. Open Postman and test the endpoints!",
    ])

    # ══════════════════════════════════════════════════════════════════════════
    # FINAL PAGE — Summary Cheat Sheet
    # ══════════════════════════════════════════════════════════════════════════
    story.append(PageBreak())
    story += h1("Express.js Quick Reference Cheat Sheet")

    cheat_data = [
        [Paragraph("<b>Task</b>", S["body_bold"]), Paragraph("<b>Code</b>", S["body_bold"])],
        [Paragraph("Create app", S["body"]),             Paragraph("const app = express();", S["code"])],
        [Paragraph("Start server", S["body"]),           Paragraph("app.listen(PORT, () => {})", S["code"])],
        [Paragraph("GET route", S["body"]),              Paragraph("app.get('/path', (req,res) => {})", S["code"])],
        [Paragraph("POST route", S["body"]),             Paragraph("app.post('/path', (req,res) => {})", S["code"])],
        [Paragraph("Route params", S["body"]),           Paragraph("req.params.id", S["code"])],
        [Paragraph("Query string", S["body"]),           Paragraph("req.query.name", S["code"])],
        [Paragraph("Request body", S["body"]),           Paragraph("req.body.email", S["code"])],
        [Paragraph("Send JSON", S["body"]),              Paragraph("res.json({ key: value })", S["code"])],
        [Paragraph("Set status", S["body"]),             Paragraph("res.status(201).json(data)", S["code"])],
        [Paragraph("Parse JSON bodies", S["body"]),      Paragraph("app.use(express.json())", S["code"])],
        [Paragraph("Static files", S["body"]),           Paragraph("app.use(express.static('public'))", S["code"])],
        [Paragraph("Use middleware", S["body"]),         Paragraph("app.use(middlewareFn)", S["code"])],
        [Paragraph("Error middleware", S["body"]),       Paragraph("app.use((err,req,res,next) => {})", S["code"])],
        [Paragraph("Pass error", S["body"]),             Paragraph("next(err)", S["code"])],
        [Paragraph("Router", S["body"]),                 Paragraph("const router = express.Router()", S["code"])],
        [Paragraph("Mount router", S["body"]),           Paragraph("app.use('/api', router)", S["code"])],
        [Paragraph("CORS", S["body"]),                   Paragraph("app.use(cors())", S["code"])],
        [Paragraph("Security headers", S["body"]),       Paragraph("app.use(helmet())", S["code"])],
        [Paragraph("HTTP logging", S["body"]),           Paragraph("app.use(morgan('dev'))", S["code"])],
        [Paragraph("Env variables", S["body"]),          Paragraph("process.env.MY_VAR", S["code"])],
    ]
    cheat_table = Table(cheat_data, colWidths=[5*cm, 9.5*cm])
    cheat_table.setStyle(TableStyle([
        ("BACKGROUND",  (0,0),(-1,0), C_BG),
        ("TEXTCOLOR",   (0,0),(-1,0), white),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[HexColor("#F8FAFC"), white]),
        ("GRID",        (0,0),(-1,-1), 0.4, C_BORDER),
        ("LEFTPADDING", (0,0),(-1,-1), 10),
        ("RIGHTPADDING",(0,0),(-1,-1), 10),
        ("TOPPADDING",  (0,0),(-1,-1), 6),
        ("BOTTOMPADDING",(0,0),(-1,-1),6),
    ]))
    story.append(cheat_table)
    story.append(sp(16))

    # Closing message
    closing_style = ParagraphStyle("cl", fontName="Helvetica-Bold", fontSize=13,
        textColor=C_H2, alignment=TA_CENTER, spaceAfter=6)
    story.append(Paragraph("You're now ready to build RESTful APIs with Express.js! 🚀", closing_style))
    story.append(Paragraph(
        "Practice by extending the Books CRUD app: add authentication with JWT, connect MongoDB with Mongoose, "
        "add file uploads with Multer, and deploy to Render or Railway.",
        ParagraphStyle("clb", fontName="Helvetica", fontSize=10.5, textColor=C_MUTED, alignment=TA_CENTER)
    ))

    return story


# ══════════════════════════════════════════════════════════════════════════════
# BUILD PDF
# ══════════════════════════════════════════════════════════════════════════════
def main():
    out_path = "/mnt/user-data/outputs/ExpressJS_Complete_Guide.pdf"
    os.makedirs("/mnt/user-data/outputs", exist_ok=True)

    doc = SimpleDocTemplate(
        out_path,
        pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=2.2*cm, bottomMargin=2.2*cm,
        title="Express.js — Complete Beginner's Guide",
        author="MERN Stack Instructor",
        subject="Express.js Tutorial",
    )

    story = build_content()

    doc.build(
        story,
        onFirstPage=on_first_page,
        onLaterPages=on_page,
    )
    print(f"PDF saved: {out_path}")

if __name__ == "__main__":
    main()