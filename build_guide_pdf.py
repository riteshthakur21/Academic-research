import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont('Helvetica-Bold', 8)
        self.setFillColor(colors.HexColor('#64748b'))
        
        # Header (Pages > 1)
        if self._pageNumber > 1:
            self.drawString(54, 752, 'BLOCKCHAIN RESEARCH PRESENTATION  |  PERSON 3: RITESH RAJ')
            self.setFont('Helvetica', 8)
            self.drawRightString(558, 752, 'SLIDES 7, 8, 9 - SCRIPT & DEFENSE GUIDE')
            self.setStrokeColor(colors.HexColor('#cbd5e1'))
            self.setLineWidth(0.75)
            self.line(54, 744, 558, 744)
            
        # Footer
        self.setFont('Helvetica', 8)
        self.setFillColor(colors.HexColor('#64748b'))
        page_str = f'Page {self._pageNumber} of {page_count}'
        self.drawRightString(558, 36, page_str)
        self.drawString(54, 36, 'Research Paper Review | Academic Presentation & Viva Defense Guide')
        self.setStrokeColor(colors.HexColor('#cbd5e1'))
        self.setLineWidth(0.75)
        self.line(54, 46, 558, 46)
        self.restoreState()

def build_pdf():
    pdf_filename = r'C:\Users\rites\OneDrive\Desktop\Research\core research\PERSON_3_Ritesh_Presentation_Script_and_Guide.pdf'
    
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )
    
    styles = getSampleStyleSheet()
    
    # Custom Palette
    c_primary = colors.HexColor('#1e3a8a')     # Dark Navy
    c_secondary = colors.HexColor('#0e7490')   # Deep Cyan/Teal
    c_dark = colors.HexColor('#0f172a')        # Slate 900
    c_body = colors.HexColor('#334155')        # Slate 700
    c_bg_light = colors.HexColor('#f8fafc')    # Slate 50
    c_box_bg = colors.HexColor('#f1f5f9')      # Slate 100
    c_border = colors.HexColor('#cbd5e1')      # Slate 300
    c_accent = colors.HexColor('#b91c1c')      # Red 700
    c_gold = colors.HexColor('#b45309')        # Amber 700
    
    # Typography Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=c_primary,
        spaceAfter=4
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=c_secondary,
        spaceAfter=10
    )
    
    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=c_primary,
        spaceBefore=10,
        spaceAfter=5,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12.5,
        textColor=c_body,
        spaceAfter=5
    )
    
    script_style = ParagraphStyle(
        'Script_Text',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=13,
        textColor=colors.HexColor('#1e293b')
    )
    
    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.8,
        leading=10.5,
        textColor=c_body
    )
    
    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.8,
        leading=10.5,
        textColor=c_dark
    )
    
    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.2,
        leading=11,
        textColor=colors.white
    )
    
    story = []
    
    # =========================================================
    # PAGE 1: TITLE BANNER, ELEVATOR PITCH & STAGE TAKEOVER
    # =========================================================
    story.append(Paragraph("BLOCKCHAIN HEALTHCARE RESEARCH PROJECT", subtitle_style))
    story.append(Paragraph("Person 3 Speaking Script & Viva Defense Master Guide", title_style))
    story.append(Spacer(1, 4))
    
    banner_data = [
        [
            Paragraph("<b>PROJECT TITLE:</b> Blockchain Beyond Cryptocurrency: Healthcare Consent Revocation Review", table_cell_bold),
            Paragraph("<b>DATE:</b> October / November 2026", table_cell)
        ],
        [
            Paragraph("<b>PRESENTER:</b> <b>RITESH RAJ (PERSON 3)</b> - Research Gap, RQ & Methodology", table_cell_bold),
            Paragraph("<b>ASSIGNED SLIDES:</b> <b>Slides 7, 8, 9</b>", table_cell)
        ],
        [
            Paragraph("<b>FOCUS:</b> Off-Chain Revocation Latency, Enforcement Completeness & Multi-Site Governance", table_cell),
            Paragraph("<b>LANGUAGE:</b> Professional Hinglish + Technical Terms", table_cell)
        ]
    ]
    t_banner = Table(banner_data, colWidths=[330, 174])
    t_banner.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_box_bg),
        ('BOX', (0,0), (-1,-1), 1, c_secondary),
        ('INNERGRID', (0,0), (-1,-1), 0.5, c_border),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_banner)
    story.append(Spacer(1, 10))
    
    # Section 1
    story.append(Paragraph("1. Instant Pitch - Agar Professor Poochein: 'Aap Log Kya Kar Rahe Ho?'", h1_style))
    story.append(Paragraph(
        "Jab bhi koi professor ya examiner pooche ki <i>'What is your research project?'</i> ya <i>'Aap log exactly kya kar rahe ho?'</i>, "
        "toh bina hichkichaye seedha ye pitch bolna. Isme topic, real-world example, problem, aur solution ka solid framework hai:",
        body_style
    ))
    
    pitch_html = (
        "<b>[Hinglish Speaking Script - Instant Pitch (~60 seconds)]</b><br/>"
        "\"Sir, humara broad research topic hai <b>Blockchain Beyond Cryptocurrency</b>, aur humne iska application "
        "<b>Healthcare Consent Management and Revocation</b> mein study kiya hai.<br/><br/>"
        "<b>Real-Life Example:</b> Maan lijiye ek patient hai <b>Rahul</b>. Usne Hospital A, Hospital B, aur Hospital C ko apne medical "
        "records access karne ki permission (consent) di. Kuch din baad Rahul ne apna consent <b>withdraw (revoke)</b> kar liya.<br/><br/>"
        "Blockchain ledger par toh turant transaction record ho jati hai ki <i>'Consent Revoked'</i>. Lekin asli problem ye hai: "
        "<b>kya Hospital B aur C ke actual internal access-control firewall ko immediately update mila, aur kya unhone Rahul ka access block kiya?</b><br/><br/>"
        "Agar Hospital B ko notification 5 minute ya 10 minute der se mili, toh us delay ke dauran unauthorized data access ho sakta hai! "
        "Is time gap ko hum <b>Revocation Propagation Delay</b> kehte hain.<br/><br/>"
        "Humara core research question ye hai ki <b>kya blockchain par consent revoke hone ke baad sabhi independent hospitals ke off-chain access-control "
        "systems mein permission completely aur time par revoke hoti hai ya nahi?</b> Humne 13 core published research papers ko critically "
        "compare karke ye research gap isolate kiya hai.\""
    )
    t_pitch = Table([[Paragraph(pitch_html, script_style)]], colWidths=[504])
    t_pitch.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#eff6ff')),
        ('BOX', (0,0), (-1,-1), 1.2, c_primary),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 9),
        ('RIGHTPADDING', (0,0), (-1,-1), 9),
    ]))
    story.append(t_pitch)
    story.append(Spacer(1, 10))
    
    # Section 2: Stage Transition
    story.append(Paragraph("2. Presentation Sequence & Mic Takeover (Transition from Person 2)", h1_style))
    story.append(Paragraph(
        "Person 2 Slide 6 (Recent evaluations: Mak, Norway, IoT2Wallets) finish karke bolega:<br/>"
        "<i>\"Now, my teammate Ritesh will explain our research gap and methodology.\"</i><br/>"
        "Tum mic lete hi ek polite smile ke saath seedha confidence se shuru karna:",
        body_style
    ))
    trans_html = (
        "<b>Takeover Line:</b> <i>\"Thank you [Teammate Name]. Respected professors and teachers, "
        "I will now present the Research Gap, our Research Question and Objectives, and the Methodology of our study.\"</i>"
    )
    story.append(Table([[Paragraph(trans_html, script_style)]], colWidths=[504], style=[
        ('BACKGROUND', (0,0), (-1,-1), c_bg_light),
        ('BOX', (0,0), (-1,-1), 0.5, c_border),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    
    # =========================================================
    # PAGE 2: SLIDE 7 — RESEARCH GAP (55 -> 5 -> 3 -> 0)
    # =========================================================
    story.append(PageBreak())
    story.append(Paragraph("3. SLIDE 7 - Research Gap: Revocation Beyond Ledger is Rarely Measured", h1_style))
    story.append(Paragraph(
        "<b>Slide Reference:</b> Source is <b>Phuyal et al. (2026)</b>, published in <i>JMIR Medical Informatics</i>. "
        "This systematic review evaluated 55 peer-reviewed studies published between 2020 and 2025.",
        body_style
    ))
    
    funnel_data = [
        [Paragraph("Metric Number", table_header), Paragraph("Exact Meaning in Published Literature", table_header), Paragraph("Significance for Our Research", table_header)],
        [
            Paragraph("<b>55 Studies</b>", table_cell_bold),
            Paragraph("Total peer-reviewed blockchain dynamic consent papers examined.", table_cell),
            Paragraph("Proves blockchain consent is widely researched.", table_cell)
        ],
        [
            Paragraph("<b>5 Studies</b>", table_cell_bold),
            Paragraph("Studies describing any mechanism to propagate revocation beyond ledger.", table_cell),
            Paragraph("Over 90% of papers only focus on on-chain state changes.", table_cell)
        ],
        [
            Paragraph("<b>3 Studies</b>", table_cell_bold),
            Paragraph("Studies that implemented or evaluated propagation beyond conceptual design.", table_cell),
            Paragraph("Most papers only propose architectures without practical evaluation.", table_cell)
        ],
        [
            Paragraph("<b>0 Studies</b>", ParagraphStyle('RedBold', parent=table_cell_bold, textColor=c_accent)),
            Paragraph("Studies that measured or quantified <b>Revocation Propagation Latency</b>.", table_cell),
            Paragraph("<b>THE CRITICAL GAP:</b> Zero evidence on how fast access is actually blocked!", table_cell)
        ]
    ]
    t_funnel = Table(funnel_data, colWidths=[75, 230, 199])
    t_funnel.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('GRID', (0,0), (-1,-1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_box_bg]),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_funnel)
    story.append(Spacer(1, 10))
    
    s7_script_html = (
        "<b>[Hinglish Speaking Script - Slide 7 (~60 seconds)]</b><br/>"
        "\"Sir, ab aate hain hamare project ke sabse important part par - <b>The Research Gap</b>.<br/><br/>"
        "Blockchain technology ko aksar promote kiya jata hai ki ye healthcare data sharing aur patient consent ko tamper-proof banata hai. "
        "Lekin jab humne <b>Phuyal et al. (2026)</b> ka systematic review analyse kiya, jisme 55 peer-reviewed research papers evaluate kiye gaye the, "
        "toh ek bohot bada operational gap nikal kar aaya:<br/>"
        "- 55 mein se sirf <b>5 papers</b> ne ye explain kiya ki blockchain ledger se bahar hospital ke access systems tak revocation kaise propagate hoga.<br/>"
        "- Sirf <b>3 papers</b> ne ise actual code ya prototype mein implement kiya.<br/>"
        "- Aur sabse critical baat: <b>ek bhi paper (0/55)</b> ne ye quantify nahi kiya ki consent revoke hone ke baad sabhi hospitals tak update pahunchne mein kitna time lagta hai, jise hum <b>Propagation Latency</b> kehte hain.<br/><br/>"
        "Iska decisive conclusion ye hai: <b>Ledger par withdrawal record ho jana aur har independent hospital ke system mein access actually block hona do alag baatein hain.</b> "
        "Existing literature logically revocable hai, lekin operational enforcement cross-institutionally unproven hai. Yahi hamara core research gap hai.\""
    )
    t_s7 = Table([[Paragraph(s7_script_html, script_style)]], colWidths=[504])
    t_s7.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#fefce8')),
        ('BOX', (0,0), (-1,-1), 1, c_gold),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 9),
        ('RIGHTPADDING', (0,0), (-1,-1), 9),
    ]))
    story.append(t_s7)
    story.append(Spacer(1, 10))
    
    story.append(Paragraph(
        "<b>Key Technical Takeaway:</b> Blockchain smart contract acts as a <b>Policy Decision Point (PDP)</b>. "
        "The hospital firewall/gateway acts as a <b>Policy Enforcement Point (PEP)</b>. The literature has tested PDP, "
        "but end-to-end synchronization to PEP is missing in multi-party environments.",
        body_style
    ))
    
    # =========================================================
    # PAGE 3: SLIDE 8 & SLIDE 9 — RQ, OBJECTIVES & METHODOLOGY
    # =========================================================
    story.append(PageBreak())
    story.append(Paragraph("4. SLIDE 8 - Research Question & Objectives", h1_style))
    story.append(Paragraph(
        "Is slide par apna Main Research Question clear English mein quote karna aur uske 4 evaluation pillars ko Hinglish mein explain karna:",
        body_style
    ))
    
    s8_script_html = (
        "<b>[Hinglish Speaking Script - Slide 8 (~60 seconds)]</b><br/>"
        "\"Is specific research gap ke base par humne apna central <b>Research Question</b> formulate kiya hai:<br/>"
        "<i>'Across evaluated blockchain healthcare consent systems, what evidence shows that withdrawal reaches every independent institution\\'s off-chain access controls completely and promptly?'</i><br/><br/>"
        "Isko answer karne ke liye humne apne research ko <b>chaar key evaluation parameters</b> mein structure kiya hai:<br/>"
        "1. <b>Latency (Propagation Delay):</b> Patient ke permission revoke karne ke baad aakhiri connected hospital ke firewall/PEP tak update pahunchne mein kitna time lagta hai?<br/>"
        "2. <b>Completeness:</b> Kya har connected institution ne future data access deny kiya, ya koi hospital stale cache ki wajah se data release karta raha?<br/>"
        "3. <b>Failure Recovery:</b> Agar network disconnection ho jaye ya koi hospital offline chala jaye, toh reconnect hone par pending revocation kaise process hota hai?<br/>"
        "4. <b>Security Assurance & Comparator:</b> Kya smart contracts ka independent audit hua hai? Aur sabse important - kya blockchain sach mein ek simple <b>Digitally Signed Audit Log</b> se behtar result deta hai ya bas unnecessary complexity add karta hai?<br/><br/>"
        "Inhi 4 parameters par humne literature ke existing evaluated systems ko compare kiya hai.\""
    )
    t_s8 = Table([[Paragraph(s8_script_html, script_style)]], colWidths=[504])
    t_s8.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f0fdf4')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#16a34a')),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 9),
        ('RIGHTPADDING', (0,0), (-1,-1), 9),
    ]))
    story.append(t_s8)
    story.append(Spacer(1, 10))
    
    story.append(Paragraph("5. SLIDE 9 - Methodology: Focused Critical Literature Review", h1_style))
    story.append(Paragraph(
        "<b>Golden Presentation Rule:</b> Clear boundaries batana hi genuine research ki pehchan hai. "
        "Methodology ko 'Focused Critical Literature Review of 13 Core Works' batana.",
        body_style
    ))
    
    s9_script_html = (
        "<b>[Hinglish Speaking Script - Slide 9 (~70 seconds)]</b><br/>"
        "\"Ab baat karte hain humari <b>Methodology</b> ki - humne ye research kaise conduct ki.<br/><br/>"
        "Humari methodology ek <b>Focused Critical Literature Review</b> hai. Humne targeted online search kiya through <b>31 October 2026</b> across PubMed, IEEE, ScienceDirect, aur NIST records.<br/><br/>"
        "Humara source set <b>13 core research works</b> par divided hai:<br/>"
        "- <b>4 Foundational Papers:</b> Miraz & Ali, Monrat et al., Hughes et al., aur Hitesh Tewari - jinhone cryptocurrency se aage blockchain ke socio-technical scope ko define kiya.<br/>"
        "- <b>3 Healthcare Systematic Reviews:</b> Lacson et al. (2024), Phuyal et al. (2026), aur Yaghobian et al. (2026) - jinhone maturity aur operational gaps map kiye.<br/>"
        "- <b>6 Evaluated Systems:</b> Jisme Despotou, Mak et al., Roman-Martinez, DeFranco NIST system, Norway Besu prototype, aur IoT2Wallets include hain.<br/><br/>"
        "Humne har study se information extract ki: unka setting, node governance (nodes kaun control karta hai), revocation path, aur measured outcomes.<br/><br/>"
        "<b>Transparent Limitations:</b> Humari methodology ki do limitations hain: pehla, ye ek purposive critical review hai, exhaustive PRISMA review nahi; aur doosra, is phase mein humne koi naya clinical experiment perform nahi kiya hai. Humara objective existing evidence ke operational gaps ko unmask karna tha.<br/><br/>"
        "<b>[Handover to Person 4]:</b> <i>'Now, my teammate Krish will present our major findings and our recommendations for the next multi-institution study. Thank you.'</i>\""
    )
    t_s9 = Table([[Paragraph(s9_script_html, script_style)]], colWidths=[504])
    t_s9.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f5f3ff')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#7c3aed')),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 9),
        ('RIGHTPADDING', (0,0), (-1,-1), 9),
    ]))
    story.append(t_s9)
    
    # =========================================================
    # PAGE 4: MASTER REFERENCE TABLE OF 13 CORE PAPERS
    # =========================================================
    story.append(PageBreak())
    story.append(Paragraph("6. Master Reference Table - 13 Core Research Works at a Glance", h1_style))
    story.append(Paragraph(
        "Agar professor poochein ki <i>'Aapke 13 papers kaunse hain aur unka kya role hai?'</i>, toh ye master table refer karna. "
        "Isme Foundation, Systematic Reviews, aur 6 Evaluated Systems ka complete comparative data hai:",
        body_style
    ))
    
    t_13_data = [
        [Paragraph("Category & Paper", table_header), Paragraph("Year", table_header), Paragraph("Architecture / Focus", table_header), Paragraph("Key Role & Limitation in Our Paper", table_header)],
        # Background
        [
            Paragraph("<b>[1] Miraz & Ali</b>", table_cell_bold),
            Paragraph("2018", table_cell),
            Paragraph("Non-crypto application survey (IoT, health, voting).", table_cell),
            Paragraph("Application map. Broad forecasts; no clinical evaluation.", table_cell)
        ],
        [
            Paragraph("<b>[2] Monrat et al.</b>", table_cell_bold),
            Paragraph("2019", table_cell),
            Paragraph("Blockchain architecture, consensus & challenges.", table_cell),
            Paragraph("Technical survey; cautions against treating all blockchains as equal.", table_cell)
        ],
        [
            Paragraph("<b>[3] Hughes et al.</b>", table_cell_bold),
            Paragraph("2019", table_cell),
            Paragraph("Management & adoption barriers review.", table_cell),
            Paragraph("Identified commercial-grade enterprise systems as very limited.", table_cell)
        ],
        [
            Paragraph("<b>[4] Hitesh Tewari</b>", table_cell_bold),
            Paragraph("2019", table_cell),
            Paragraph("Blockchain PKI, identity & network services.", table_cell),
            Paragraph("Conceptual PKI architecture; no healthcare consent evaluation.", table_cell)
        ],
        # Reviews
        [
            Paragraph("<b>[5] Lacson et al.</b>", table_cell_bold),
            Paragraph("2024", table_cell),
            Paragraph("Biomedical blockchain review (JAMIA).", table_cell),
            Paragraph("11 studies with quantitative tests; only 1 deployed at medical site.", table_cell)
        ],
        [
            Paragraph("<b>[6] Phuyal et al.</b>", table_cell_bold),
            Paragraph("2026", table_cell),
            Paragraph("Dynamic & revocable consent review (55 papers).", table_cell),
            Paragraph("<b>Primary Gap Source:</b> 5 described propagation, 3 tested, 0 latency.", table_cell)
        ],
        [
            Paragraph("<b>[7] Yaghobian et al.</b>", table_cell_bold),
            Paragraph("2026", table_cell),
            Paragraph("Digital health evidence gap map (892 studies).", table_cell),
            Paragraph("455 simulations, 418 prototypes, 18 pilots, only 1 live deployment.", table_cell)
        ],
        # Evaluated Systems
        [
            Paragraph("<b>[8] Despotou et al.</b>", table_cell_bold),
            Paragraph("2020", table_cell),
            Paragraph("Dovetail digital consent app (diabetes pilot).", table_cell),
            Paragraph("23 patients, 13 staff. Evaluated perceptions only, not technical latency.", table_cell)
        ],
        [
            Paragraph("<b>[9] Mak et al.</b>", table_cell_bold),
            Paragraph("2021", table_cell),
            Paragraph("Hyperledger Fabric trial pilot across 5 Canadian sites.", table_cell),
            Paragraph("Remote monitoring vs on-site standard; does not isolate ledger effect.", table_cell)
        ],
        [
            Paragraph("<b>[10] Roman-Martinez</b>", table_cell_bold),
            Paragraph("2023", table_cell),
            Paragraph("Service-oriented architecture modeling 3 hospitals.", table_cell),
            Paragraph("All Docker nodes ran on 1 PC; failed under heavy load.", table_cell)
        ],
        [
            Paragraph("<b>[11] DeFranco et al.</b>", table_cell_bold),
            Paragraph("2024", table_cell),
            Paragraph("NIST secure federated clinical data sharing.", table_cell),
            Paragraph("Synthetic data proof of concept; live multi-site latency untested.", table_cell)
        ],
        [
            Paragraph("<b>[12] Norway System</b>", table_cell_bold),
            Paragraph("2026", table_cell),
            Paragraph("5-node Besu consortium with openEHR-FHIR bridge.", table_cell),
            Paragraph("Workflow <3s, ZKP check 0.42s; synthetic data in simulated hospital.", table_cell)
        ],
        [
            Paragraph("<b>[13] IoT2Wallets</b>", table_cell_bold),
            Paragraph("2026", table_cell),
            Paragraph("Parkinson's IoT monitoring pilot (18 pts, 20 pros).", table_cell),
            Paragraph("0 failures in 200 tests; but all 4 nodes run by 1 team; no multi-party trust test.", table_cell)
        ]
    ]
    t_13 = Table(t_13_data, colWidths=[105, 32, 175, 192])
    t_13.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_secondary),
        ('GRID', (0,0), (-1,-1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_box_bg]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_13)
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "<b>Important Observation:</b> In 6 evaluated systems, NONE conducted a direct head-to-head performance "
        "and security comparison against a conventional <b>Digitally Signed Audit Log (HMAC / Merkle Tree based)</b>. "
        "Therefore, claims of blockchain superiority remain unproven in empirical literature.",
        body_style
    ))
    
    # =========================================================
    # PAGE 5: VIVA DEFENSE QUESTIONS 1 TO 5
    # =========================================================
    story.append(PageBreak())
    story.append(Paragraph("7. Viva Defense: Top 8 Tough Professor Questions & Winning Answers", h1_style))
    story.append(Paragraph(
        "Examiners aur professors aksar Person 3 se sabse tough technical aur methodological questions poochte hain. "
        "In answers ko apne dimaag mein baitha lo:",
        body_style
    ))
    
    qa_p1 = [
        (
            "Q1: Aapne khud ka blockchain code ya system kyu develop nahi kiya?",
            "\"Sir, academic research ka pehla rule hota hai valid problem identify karna. Agar hum bina literature samjhe ek generic Solidity smart contract bana dete, toh hum bhi wahi repeat karte jo pichle 418 prototypes ne kiya - ledger par 'Consent Revoked' print kar diya, lekin actual multi-hospital synchronization solve nahi kiya. Humne focused critical review isliye kiya taaki real-world operational gap ko isolate kiya ja sake, aur next phase ke experimental testbed ka benchmark design taiyar ho sake.\""
        ),
        (
            "Q2: On-chain latency aur Revocation Propagation Latency mein kya difference hai?",
            "\"Sir, On-chain latency ka matlab hai transaction blockchain ke block mein confirm hone ka time (jaise Besu ya Fabric par 1 se 3 seconds). Lekin Propagation Latency ka matlab hai block confirm hone ke baad, off-chain independent hospital ke internal access point (Policy Enforcement Point - PEP) tak message pahunchne aur wahan actual permission block hone tak ka total end-to-end time. Asli security risk isi propagation delay ke dauran hota hai.\""
        ),
        (
            "Q3: Agar hospital ne pehle hi patient ki medical report download kar rakhi ho, toh kya blockchain use delete kar sakta hai?",
            "\"Nahi sir, absolutely not! Blockchain kisi bhi hospital ke local hard disk ya private database se already downloaded file delete nahi kar sakta. Blockchain sirf future access authorization ko revoke kar sakta hai. Isliye humne apne paper ke scope mein clearly define kiya hai ki hum future access enforcement aur policy synchronization evaluate kar rahe hain.\""
        ),
        (
            "Q4: Blockchain ki jagah agar hum normal centralized database ya digitally signed audit log use karein toh kya kami hai?",
            "\"Sir, yahi humare research ki sabse badi finding hai! Agar ek hi research team ya ek hi central body saare nodes chala rahi hai (jaise IoT2Wallets mein hua), toh blockchain ka koi fayda nahi hai. Wahan ek digitally signed audit log (jaise Certificate Transparency log) bohot zyada fast, sasta aur simple alternative hai. Blockchain sirf tab justify hota hai jab multiple independent hospitals bina kisi central authority ke ek shared record par trust karna chahte hain.\""
        ),
        (
            "Q5: Policy Enforcement Point (PEP) aur Policy Decision Point (PDP) kya hote hain?",
            "\"Sir, security architecture mein PDP (Policy Decision Point) rule decide karta hai - yaani blockchain ka smart contract jo check karta hai ki patient ka consent valid hai ya revoked. Aur PEP (Policy Enforcement Point) hospital ka firewall ya API gateway hota hai jo us rule ko actually execute karke unauthorized request ko physical network par deny karta hai. Gap PDP aur PEP ke beech ke delay mein hai.\""
        )
    ]
    
    for q, a in qa_p1:
        q_box = [
            Paragraph(f"<b>{q}</b>", ParagraphStyle('QStyle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=c_primary)),
            Spacer(1, 2),
            Paragraph(a, ParagraphStyle('AStyle', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11.5, textColor=c_dark))
        ]
        t_qa = Table([[q_box]], colWidths=[504])
        t_qa.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), c_bg_light),
            ('BOX', (0,0), (-1,-1), 0.5, c_border),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 7),
            ('RIGHTPADDING', (0,0), (-1,-1), 7),
        ]))
        story.append(t_qa)
        story.append(Spacer(1, 4))
        
    # =========================================================
    # PAGE 6: VIVA QUESTIONS 6 TO 8 & PRESENTATION GOLDEN RULES
    # =========================================================
    story.append(PageBreak())
    qa_p2 = [
        (
            "Q6: Slide 4 aur 7 ke 2026 wale citations itne specific kyu hain? Kya ye actual papers hain?",
            "\"Yes sir, absolutely! Slide 4 ka citation Yaghobian et al. (October 2026, Journal of Medical Internet Research) hai jisme 892 studies ka evidence gap map hai. Aur Slide 7 ka citation Phuyal et al. (2026, JMIR Medical Informatics) hai jisme 55 peer-reviewed dynamic consent studies ka systematic review hai. Dono bilkul recent 2026 ke published benchmark papers hain.\""
        ),
        (
            "Q7: Agar network fail ho jaye ya internet chala jaye, toh system kaise behave karna chahiye?",
            "\"Sir, fail-safe architecture ka rule hai 'Fail-Closed' - yaani agar kisi hospital ka connection blockchain se toot jaye aur wo latest consent status verify na kar paye, toh use sensitive health record ka access block kar dena chahiye jab tak connection restore na ho. Reconnection ke baad pending revocation events sabse pehle sync hone chahiye.\""
        ),
        (
            "Q8: Slide 9 mein aapne 'No pooled meta-analysis' kyu likha hai?",
            "\"Sir, meta-analysis sirf tab calculate hoti hai jab studies mein same metrics aur similar test environments hon. Humare 6 evaluated systems alag-alag hain: Despotou patient perception check karta hai, Mak trial costs dekhta hai, Roman-Martinez simulated load dekhta hai, aur IoT2Wallets Parkinson IoT gateway dekhta hai. Unka koi single statistical average nikalna methodologically galat hota, isliye humne narrative critical synthesis use kiya.\""
        )
    ]
    
    for q, a in qa_p2:
        q_box = [
            Paragraph(f"<b>{q}</b>", ParagraphStyle('QStyle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=c_primary)),
            Spacer(1, 2),
            Paragraph(a, ParagraphStyle('AStyle', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11.5, textColor=c_dark))
        ]
        t_qa = Table([[q_box]], colWidths=[504])
        t_qa.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), c_bg_light),
            ('BOX', (0,0), (-1,-1), 0.5, c_border),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 7),
            ('RIGHTPADDING', (0,0), (-1,-1), 7),
        ]))
        story.append(t_qa)
        story.append(Spacer(1, 4))
        
    story.append(Spacer(1, 8))
    story.append(Paragraph("8. Presentation Day Golden Rules for Ritesh (Person 3)", h1_style))
    story.append(Paragraph(
        "1. <b>Numbers ko natural flow mein bolo:</b> '55 mein se 5, phir 3, aur 0' - ye sequence examiner ke dimaag mein instantly stick hoti hai.<br/>"
        "2. <b>Rahul ka hospital example zaroor use karo:</b> Technical baaton ke beech jab real-world example dete ho, toh professors ko turant pata chal jata hai ki student ne topic deep mein samjha hai.<br/>"
        "3. <b>Pace medium rakho:</b> Har bullet point ke baad 1-2 second ka pause lo taaki professors slide aur tumhari baat ko sink in kar sakein.<br/>"
        "4. <b>Never overclaim:</b> Agar professor poochein ki 'kya aapne hospital mein live test kiya?', toh openly bolna: 'Nahi sir, current phase critical literature synthesis hai; multi-institution live testing next phase ka proposed work hai.' Honesty brings top academic scores!",
        body_style
    ))
    
    doc.build(story, canvasmaker=NumberedCanvas)
    print("Clean PDF generated successfully at:", pdf_filename)

if __name__ == '__main__':
    build_pdf()
