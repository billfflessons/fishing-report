import sys
from pypdf import PdfReader,PdfWriter
from pypdf.generic import NameObject as N,DictionaryObject as D,BooleanObject,TextStringObject
w=PdfWriter();w.append(PdfReader(sys.argv[1]));fonts=D()
for k,b in (("/Times-Roman","Times-Roman"),("/Times-Italic","Times-Italic"),("/Courier-Bold","Courier-Bold"),("/Time","Times-Roman"),("/TiIt","Times-Italic"),("/CoBo","Courier-Bold"),("/Helv","Helvetica")):
    fonts[N(k)]=w._add_object(D({N("/Type"):N("/Font"),N("/Subtype"):N("/Type1"),N("/BaseFont"):N("/"+b),N("/Encoding"):N("/WinAnsiEncoding")}))
af=w._root_object["/AcroForm"];af[N("/DR")]=D({N("/Font"):fonts});af[N("/DA")]=TextStringObject("/Time 12 Tf 0 g");af[N("/NeedAppearances")]=BooleanObject(True)
w.add_metadata({"/Title":"Gift Certificate - Bill Ward's School of Fly Fishing"});w.write(sys.argv[2])
