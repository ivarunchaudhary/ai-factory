"""Render the rehearsal slides. Install reportlab and run from this directory."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
from textwrap import wrap

slides = [
    ("AI Factory", "06", "coding agents", "One job enters a BAND room. A release needs evidence from an independent checker and an offline container review.", "Practice build   /   Dark Factory Hackathon"),
    ("The missing file", "02", "rehearsal", "A container passed in the working folder. The tagged archive lacked the source script, so a clean build failed.", "Product evidence   /   c935279 was incomplete"),
    ("A single writer", "01", "Git committer", "Builders name the files they changed. Planner commits those paths and records progress separately. Checker tests the named snapshot.", "Source and platform   /   separate ownership"),
    ("The handoff", "02", "independent reviews", "Checker proves the stage and runs regression checks. Gatekeeper rebuilds offline and can stop the release.", "Planner routes every gate request"),
    ("Recovery rules", "03", "attempts per stage", "After two confirmed failures, Debugger proposes a new approach. A third failure becomes a documented skip. A regression still blocks release.", "Hardening ends when the release reserve starts"),
    ("When a seat stalls", "02", "silence notices", "Watchdog alerts Planner. The standby can take over the source lane. The normal interval is five minutes. Controlled practice uses one minute.", "Practice automation   /   confirm eligibility at kickoff"),
    ("An offline result", "5 / 5", "checks in each environment", "The same archive passed on the host and inside the container. Its entrypoint returned the expected character and newline.", "Practice 3   /   f37a11f   /   6 min 37 s"),
    ("Where the process fell short", "04", "routing findings", "A status copy, a duplicate gate request, a preview and a terminal mention caused extra turns. The revised rules require a single complete verdict.", "Practice 3   /   15 text messages"),
    ("What we measured", "$1.22", "OpenCode estimate", "DeepSeek and Grok estimates sum to $1.22 for practice 3. Codex recorded 555,865 tokens separately. Subscription charges and remaining quota are unknown.", "Local estimates   /   no provider invoice"),
    ("What judges can verify", "01", "release hash", "Match the stage ledger, exported room, verified archive and container verdict. Replace rehearsal metrics with the official run before submission.", "FACTORY.md   /   SETUP.md   /   runs   /   mandates"),
]
c = Canvas("practice-deck.pdf", pagesize=(960, 540))
c.setTitle("AI Factory | Practice review")
def label(x, y, content, size, color, font="Helvetica"):
    assert x + stringWidth(content, font, size) < 940, content
    c.setFont(font, size)
    c.setFillColor(HexColor(color))
    c.drawString(x, y, content)

for i, (title, metric, unit, body, footer) in enumerate(slides, 1):
    ink, mint, muted = "#F4F5EE", "#83E9C3", "#AEC0CA"
    c.setFillColor(HexColor("#0C1C28"))
    c.rect(0, 0, 960, 540, fill=1, stroke=0)
    label(54, 488, "AI FACTORY    /    PRACTICE REVIEW", 12, mint, "Courier-Bold")
    label(828, 488, f"{i:02}  /  10", 12, muted, "Courier")
    label(54, 396, title, 46, ink, "Helvetica-Bold")
    label(54, 234, metric, 82, mint, "Helvetica-Bold")
    label(58, 197, unit, 18, muted)
    for j, line in enumerate(wrap(body, 40)):
        label(420, 287 - 31*j, line, 22, ink)
    label(54, 67, footer, 15, muted, "Courier")
    for k in range(10):
        c.setFillColor(HexColor(mint if k < i else "#304451"))
        c.rect(54+86*k, 34, 78, 4, fill=1, stroke=0)
    c.showPage()
c.save()
