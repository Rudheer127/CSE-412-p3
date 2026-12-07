from playwright.sync_api import sync_playwright
RH,HH=36,46
def box(x,y,w,title,rows):
    h=HH+RH*len(rows)
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="#1f2a44" stroke-width="2.5"/>'
    s+=f'<rect x="{x}" y="{y}" width="{w}" height="{HH}" fill="#dfe6f5" stroke="#1f2a44" stroke-width="2.5"/>'
    s+=f'<text x="{x+w/2}" y="{y+31}" text-anchor="middle" font-size="25" font-weight="700">{title}</text>'
    for i,r in enumerate(rows):
        s+=f'<text x="{x+16}" y="{y+HH+RH*i+25}" font-size="21">{r}</text>'
    return s
o=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="940" viewBox="0 0 1600 940" font-family="Arial,Helvetica,sans-serif" fill="#111"><rect width="1600" height="940" fill="#fff"/>',
'<text x="40" y="58" font-size="40" font-weight="700">Tax Record Organizer: ER Diagram</text>',
'<text x="40" y="94" font-size="21" fill="#444">Each tax record is grouped under one user and one tax year.</text>']
o.append(box(60,190,370,"USER",["user_id [PK]","full_name","email [unique]","password_hash [added in Phase 3]"]))
o.append(box(640,150,430,"TAX_YEAR",["tax_year_id [PK]","user_id [FK]","tax_year","record_status","result_type [optional]","result_amount [optional]"]))
o.append('<line x1="430" y1="280" x2="640" y2="280" stroke="#1f2a44" stroke-width="2.5"/>')
o.append('<text x="535" y="262" text-anchor="middle" font-size="19" font-weight="700">keeps records for</text><text x="446" y="312" font-size="20" font-weight="700">1</text><text x="578" y="312" font-size="20" font-weight="700">0..*</text>')
xs=[40,430,820,1210]; W=340; top=600
data=[("INCOME_RECORD","has income",["income_id [PK]","tax_year_id [FK]","income_source","amount","record_date","note [optional]"]),
("EXPENSE_RECORD","has expenses",["expense_id [PK]","tax_year_id [FK]","category","amount","record_date","note [optional]"]),
("TAX_PAYMENT","has payments",["payment_id [PK]","tax_year_id [FK]","payment_type","amount","payment_date"]),
("TAX_DOCUMENT","has documents",["document_id [PK]","tax_year_id [FK]","document_type","document_name","received_status","date_received [optional]"])]
cx=[x+W/2 for x in xs]
ty_bottom=150+HH+RH*6
o.append(f'<line x1="855" y1="{ty_bottom}" x2="855" y2="500" stroke="#1f2a44" stroke-width="2.5"/><line x1="{cx[0]}" y1="500" x2="{cx[-1]}" y2="500" stroke="#1f2a44" stroke-width="2.5"/>')
for (t,l,r),x,c in zip(data,xs,cx):
    o.append(f'<line x1="{c}" y1="500" x2="{c}" y2="{top}" stroke="#1f2a44" stroke-width="2.5"/>')
    o.append(f'<text x="{c-14}" y="560" text-anchor="end" font-size="19" font-weight="700">{l}</text><text x="{c+10}" y="530" font-size="20" font-weight="700">1</text><text x="{c+10}" y="588" font-size="20" font-weight="700">0..*</text>')
    o.append(box(x,top,W,t,r))
o.append('<text x="40" y="905" font-size="18" fill="#444">PK = primary key    FK = foreign key    1 = one    0..* = zero or more</text><text x="40" y="928" font-size="18" fill="#444">One tax year per user per year. The user enters the refund or amount owed after filing.</text></svg>')
html="<body style='margin:0'>"+"".join(o)
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome"); pg=b.new_page(viewport={"width":1600,"height":940},device_scale_factor=2)
    pg.set_content(html); pg.screenshot(path="screenshots/er_diagram.png"); b.close()
