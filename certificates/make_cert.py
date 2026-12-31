import sys
from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color
G="/usr/share/fonts/truetype/google-fonts/ofl/"
for n,p in (("Cardo","cardo/Cardo-Regular"),("Cardo-Bold","cardo/Cardo-Bold"),("Cardo-Italic","cardo/Cardo-Italic"),("Crimson-Italic","crimsontext/CrimsonText-Italic"),("Crimson-SBI","crimsontext/CrimsonText-SemiBoldItalic"),("Fira","firasans/FiraSans-Regular"),("Fira-Med","firasans/FiraSans-Medium"),("Fira-SB","firasans/FiraSans-SemiBold"),("Fira-Light","firasans/FiraSans-Light")):
    pdfmetrics.registerFont(TTFont(n,G+p+".ttf"))
NAVY=HexColor("#13293A");NAVY2=HexColor("#1C3A4F");CREAM=HexColor("#F8F3E6");GOLD=HexColor("#B48A45");GOLD_L=HexColor("#D9BC85");TEAL=HexColor("#2F7F86");INK=HexColor("#22313A");MUTED=HexColor("#5B666C")
W,H=landscape(letter)
c=canvas.Canvas(sys.argv[1],pagesize=(W,H))
c.setTitle("Gift Certificate - Bill Ward's School of Fly Fishing");c.setAuthor("Bill Ward's School of Fly Fishing")
def spaced(text,x,y,font,size,spacing,color,align="left"):
    c.setFont(font,size);c.setFillColor(color)
    ws=[pdfmetrics.stringWidth(ch,font,size) for ch in text]
    if align=="center": x-=(sum(ws)+spacing*(len(text)-1))/2
    for ch,w in zip(text,ws): c.drawString(x,y,ch); x+=w+spacing
c.setFillColor(NAVY);c.rect(0,0,W,H,stroke=0,fill=1)
M=22;c.setFillColor(CREAM);c.rect(M,M,W-2*M,H-2*M,stroke=0,fill=1)
PX=520;c.setFillColor(NAVY2);c.rect(PX,M,W-M-PX,H-2*M,stroke=0,fill=1)
c.setStrokeColor(GOLD);c.setLineWidth(1.4);c.rect(M+12,M+12,PX-M-24,H-2*M-24,stroke=1,fill=0)
c.setLineWidth(.5);c.rect(M+17,M+17,PX-M-34,H-2*M-34,stroke=1,fill=0)
LX=66;CX=(M+PX)/2
spaced("BILL WARD'S SCHOOL OF FLY FISHING",CX,532,"Fira-SB",10.5,2.6,GOLD,"center")
c.setStrokeColor(GOLD);c.setLineWidth(.8);c.line(CX-70,519,CX-8,519);c.line(CX+8,519,CX+70,519)
c.setFillColor(GOLD);c.saveState();c.translate(CX,519);c.rotate(45);c.rect(-3,-3,6,6,stroke=0,fill=1);c.restoreState()
c.setFillColor(INK);c.setFont("Cardo",58);c.drawCentredString(CX,455,"Gift Certificate")
c.setFont("Crimson-Italic",19);c.setFillColor(TEAL);c.drawCentredString(CX,425,"A private fly fishing lesson with Bill Ward")
form=c.acroForm
def label(t,x,y): spaced(t,x,y,"Fira-SB",8.5,1.8,GOLD)
def line(x,y,w): c.setStrokeColor(HexColor("#C9B48A"));c.setLineWidth(.7);c.line(x,y,x+w,y)
def tf(name,x,y,w,h,font,size,tip): form.textfield(name=name,x=x,y=y,width=w,height=h,value="",fontName=font,fontSize=size,borderWidth=0,borderColor=None,fillColor=None,textColor=INK,forceBorder=False,tooltip=tip)
FW=400
label("THE LESSON",LX,386);line(LX,362,FW);tf("lesson",LX,363,FW,20,"Times-Roman",12.5,"Lesson on this certificate")
label("TO",LX,336);line(LX,312,190);tf("to",LX,313,190,20,"Times-Italic",15,"Recipient's name")
label("FROM",LX+210,336);line(LX+210,312,190);tf("from",LX+210,313,190,20,"Times-Italic",15,"Giver's name")
label("MESSAGE",LX,286)
for i,yy in enumerate((262,240,218)): line(LX,yy,FW);tf("message%d"%(i+1),LX,yy+1,FW,19,"Times-Italic",13,"Personal message, line %d"%(i+1))
label("CERTIFICATE CODE",LX,182);line(LX,158,190);tf("code",LX,159,190,20,"Courier-Bold",14,"Acuity certificate code")
label("VALID UNTIL",LX+210,182);line(LX+210,158,190);tf("valid",LX+210,159,190,20,"Times-Roman",14,"Expiry date")
c.setFillColor(INK);c.setFont("Crimson-SBI",30);c.drawString(LX,92,"Bill Ward")
c.setStrokeColor(GOLD);c.setLineWidth(.7);c.line(LX,86,LX+190,86)
c.setFont("Fira",8.5);c.setFillColor(MUTED);c.drawString(LX,74,"Bill Ward, FFF Certified Casting Instructor")
sx,sy=432,104
c.setFillColor(GOLD);c.circle(sx,sy,40,stroke=0,fill=1);c.setStrokeColor(CREAM);c.setLineWidth(1);c.circle(sx,sy,35,stroke=1,fill=0);c.setLineWidth(.5);c.circle(sx,sy,32,stroke=1,fill=0)
c.setFillColor(CREAM);c.setFont("Fira-SB",7.5);c.drawCentredString(sx,sy+13,"TEACHING");c.setFont("Cardo-Bold",13);c.drawCentredString(sx,sy-3,"Since");c.drawCentredString(sx,sy-17,"1979")
RX=PX+30;RW=W-M-PX-60
spaced("HOW TO BOOK",RX,528,"Fira-SB",10,2.4,GOLD_L);c.setStrokeColor(GOLD);c.setLineWidth(.8);c.line(RX,518,RX+40,518)
c.setFillColor(CREAM);c.setFont("Cardo",20);c.drawString(RX,486,"Call or text Bill")
WH=HexColor("#FFFFFF");LG=HexColor("#D8E1E5")
for f,s,col,y,t in (("Cardo-Bold",26,WH,456,"(415) 571-6149"),("Fira-Light",11,LG,432,"or book online at"),("Fira-Med",11,WH,417,"flycastinginstruction.com"),("Fira-Light",11,LG,402,"with your certificate code.")):
    c.setFont(f,s);c.setFillColor(col);c.drawString(RX,y,t)
def info(title,lines,y):
    spaced(title,RX,y,"Fira-SB",8.5,1.8,GOLD_L);c.setFont("Fira",10.5);c.setFillColor(HexColor("#EEF2F3"))
    for i,l in enumerate(lines): c.drawString(RX,y-16-i*14,l)
info("WHEN",["7 days a week, year-round,","starting at 9 a.m."],364)
info("WHERE",["Marlin Park, 1001 Marlin Ave,","Foster City, CA"],302)
info("WHAT TO EXPECT",["A private casting lesson taught","personally by Bill. No experience","needed. All equipment provided","at no charge."],240)
c.setStrokeColor(Color(.85,.74,.52,alpha=.5));c.setLineWidth(.5);c.line(RX,132,RX+RW,132)
c.setFont("Fira",8.6);c.setFillColor(GOLD_L)
for i,l in enumerate(["IGFA World Record Holder","Hall of Fame","FFF Certified Casting Instructor"]): c.drawString(RX,114-i*12.5,l)
c.setFont("Fira-Light",8.6);c.setFillColor(HexColor("#B9C6CC"));c.drawString(RX,54,"Valid for 365 days from the date of purchase.")
c.showPage();c.save()
