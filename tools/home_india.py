import re, json, html
P='/home/claude/mayanktayal-website/static/index.html'
t=open(P,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global t
    n=t.count(old)
    assert n>=1, 'MISSING: '+old[:90]
    t=t.replace(old,new) if cnt=='all' else t.replace(old,new,cnt)
def rex(pat,new,flags=re.S):
    global t
    t2,n=re.subn(pat,new,t,count=1,flags=flags); assert n==1,'REGEX MISSING: '+pat[:80]; t=t2
states=json.load(open('/home/claude/mayanktayal-website/content/states.json'))
states_sorted=sorted(states,key=lambda s:s['name'])
opts=''.join('<option value="%s">%s</option>'%(html.escape(s['name']),html.escape(s['name'])) for s in states_sorted)

# ---------- HEAD
rex(r'<title>.*?</title>','<title>RERA Consultant India | RERA Registration, QPR &amp; Compliance – CA Mayank Tayal</title>')
rex(r'<meta name="description"[^>]*>','<meta name="description" content="RERA consultant for promoters, agents and homebuyers across India: RERA registration, agent registration, QPR filing, CA certificates, audit and complaints. Call +91 96277 75675.">')
rex(r'<meta name="keywords"[^>]*>','<meta name="keywords" content="RERA consultant, RERA consultant in India, RERA registration, RERA project registration, RERA agent registration, RERA agent license, RERA QPR filing, RERA quarterly progress report, RERA Form 3 CA certificate, RERA annual audit Form 5, RERA complaint, RERA delay interest, RERA consultant near me, MahaRERA consultant, UP RERA registration, Haryana RERA consultant, Karnataka RERA, RERA consultant Dehradun">')
rex(r'<meta name="geo\.region"[^>]*><meta name="geo\.placename"[^>]*>','<meta name="geo.region" content="IN"><meta name="geo.placename" content="India">')
rex(r'<meta property="og:title"[^>]*>','<meta property="og:title" content="RERA Consultant India – CA Mayank Tayal &amp; Co.">')
rex(r'<meta property="og:description"[^>]*>','<meta property="og:description" content="RERA registration, agent registration, QPR filing, CA certificates, audit, complaints and appeals for clients in every Indian state.">')
rex(r'<meta property="og:image:alt"[^>]*>','<meta property="og:image:alt" content="CA Mayank Tayal &amp; Co. – RERA Consultant, India">')
rex(r'<meta name="twitter:title"[^>]*>','<meta name="twitter:title" content="CA Mayank Tayal &amp; Co. – RERA Consultant, India">')
# LegalService schema: rewrite description, areaServed, knowsAbout
m=re.search(r'<script type="application/ld\+json">(.*?)</script>',t,re.S)
ld=json.loads(m.group(1))
ld['description']="RERA consultant serving promoters, real estate agents and homebuyers across India: RERA project registration, agent registration and renewal, quarterly progress reports, CA certificates, annual audit, complaints and appeals. Head office in Dehradun."
ld['areaServed']=[{"@type":"Country","name":"India"}]+[{"@type":"State","name":s['name']} for s in states_sorted]
ld['knowsAbout']=["RERA registration","RERA agent registration","RERA quarterly progress report","RERA Form 3 CA certificate","RERA annual audit","RERA complaint","Real Estate (Regulation and Development) Act, 2016","MahaRERA","UP RERA","Haryana RERA","Karnataka RERA","Uttarakhand RERA","RERA and insolvency (IBC)"]
for k in ['keywords']:
    if k in ld: ld[k]="RERA consultant India, RERA registration, RERA agent registration, RERA QPR, RERA complaint, RERA consultant Dehradun"
t=t[:m.start(1)]+'\n'+json.dumps(ld,ensure_ascii=False,indent=2)+'\n'+t[m.end(1):]

FAQS=[
("Is RERA registration mandatory for every real estate project in India?","Yes, for projects covered by Section 3 of the RERA Act. A promoter cannot advertise, market, book or sell a project unless it is registered with the RERA authority of the state where it is located. Projects on land of up to 500 sq m, or with up to eight apartments, are exempt under the Act, though a state may lower these limits."),
("Do real estate agents and brokers need RERA registration in every state?","Yes. Under Section 9, an agent must register with the RERA authority of each state in which they facilitate sales. An agent working in Delhi, Noida and Gurugram, for example, needs registration in Delhi, Uttar Pradesh and Haryana."),
("What is the RERA quarterly progress report (QPR)?","Section 11 requires promoters to update bookings, approvals and construction status on the RERA portal every quarter. Many states prescribe a formal QPR with deadlines and with certificates from the architect, engineer and Chartered Accountant. Late filing attracts penalties and notices."),
("What is the 70% rule and the RERA Form 3 CA certificate?","Promoters must deposit 70% of the money collected from buyers in a separate project bank account. Withdrawals are allowed only in proportion to completion and must be certified by an engineer, an architect and a practising Chartered Accountant. The CA's certificate is commonly called Form 3."),
("What can a homebuyer claim if possession is delayed?","Under Section 18, the buyer can either withdraw and claim a full refund with interest, or stay in the project and receive interest for every month of delay. The interest rate is set by state rules, usually SBI's highest MCLR plus 2%."),
("Can a RERA order be appealed?","Yes. An order of the RERA authority or adjudicating officer can be appealed before the state Real Estate Appellate Tribunal within 60 days (Section 44), and a Tribunal order before the High Court within 60 days (Section 58)."),
("Do you handle RERA work outside Uttarakhand?","Yes. We work with promoters, agents and homebuyers in every state and union territory, under that state's own RERA rules and portal. Most work is done online, with documents signed digitally where the portal allows. Our head office is in Dehradun."),
("Why choose a Chartered Accountant as your RERA consultant?","Key RERA filings, such as withdrawal certificates, the annual audit of project accounts and the financial parts of quarterly reports, need a practising Chartered Accountant. CA Mayank Tayal is also a registered Insolvency Professional (IBBI), which helps with stressed and insolvent real estate projects."),
]
faq_ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQS]}
ms=list(re.finditer(r'<script type="application/ld\+json">(.*?)</script>',t,re.S))
fq=[x for x in ms if '"FAQPage"' in x.group(1)][0]
t=t[:fq.start(1)]+'\n'+json.dumps(faq_ld,ensure_ascii=False,indent=1)+'\n'+t[fq.end(1):]

# ---------- TOP BAR + STATE FOCUS SELECT
rep('HQ: 6 Cross Road, Dehradun | Serving All 13 Districts of Uttarakhand','HQ: 6 Cross Road, Dehradun | RERA Services Across All States of India')
rex(r'<select id="districtSelect"(.*?)>.*?</select>', r'<select id="districtSelect"\1><option value="all">📍 Select Your State</option>'+opts.replace('\\','\\\\')+'</select>')
# ---------- HERO
rep('<i class="fa-solid fa-award"></i> #1 RERA Legal & Compliance Authority in Uttarakhand','<i class="fa-solid fa-award"></i> RERA Consultant for All States of India')
rep('Specialized RERA Consultancy in <span class="text-transparent bg-clip-text gold-gradient" id="heroDistrictText">Uttarakhand</span> | Seamless Project Registration, Agent Enrollment, Statutory Compliance','RERA Consultant Across <span class="text-transparent bg-clip-text gold-gradient" id="heroDistrictText">India</span> | RERA Registration, Agent Registration, QPR Compliance')
rex(r'We empower real estate developers, promoters, and homebuyers across <strong>.*?</strong>.*?(</p>)',
    r'We help real estate developers, promoters, agents and homebuyers across India &mdash; <strong>Mumbai, Pune, Delhi NCR, Noida, Gurugram, Bengaluru, Hyderabad, Chennai, Ahmedabad, Lucknow, Jaipur, Kolkata and Dehradun</strong> &mdash; with RERA registration, quarterly compliance, CA certification, complaints and appeals.\1')
rep('UK-RERA Statutory Accuracy','RERA Statutory Accuracy')
rep('<div class="text-2xl sm:text-3xl font-extrabold text-gold-400">13 Dist.</div>','<div class="text-2xl sm:text-3xl font-extrabold text-gold-400">36</div>')
rex(r'(<div class="text-2xl sm:text-3xl font-extrabold text-gold-400">36</div>\s*<div[^>]*>)[^<]*(</div>)', r'\1States &amp; UTs Covered\2')
rep('Select your status to get tailored advice for Uttarakhand RERA matters.','Select your status and state to get tailored advice for your RERA matter.')
rep('<label class="block text-xs font-semibold text-slate-300 mb-1.5">District Location:</label>','<label class="block text-xs font-semibold text-slate-300 mb-1.5">State / UT:</label>')
rex(r'(<select id="evalDistrict"[^>]*>).*?</select>', lambda m: m.group(1)+opts+'</select>')
rep('<span>Pan-Uttarakhand Service</span>','<span>Pan-India Service</span>','all')
rex(r'<div class="stat"><b><span data-count="13">13</span></b><small>Districts Covered</small></div>','<div class="stat"><b><span data-count="36">36</span></b><small>States &amp; UTs Covered</small></div>')
# ---------- WHY
rex(r'<h3>Built for Uttarakhand</h3><p>[^<]*</p>','<h3>Built for Every State</h3><p>Hands-on with each state\'s RERA rules, portals and deadlines &mdash; MahaRERA, UP RERA, HRERA, K-RERA, Uttarakhand RERA and more &mdash; with the head office in Dehradun.</p>')
# ---------- SERVICES
rep('Specialized Legal & Compliance Services Across Uttarakhand','RERA Registration &amp; Compliance Services Across India')
rep("statutory compensation under UK-RERA laws.","statutory compensation under the RERA Act and each state's rules.")
rex(r'fast-track approval on the UK-RERA portal for residential &amp; commercial layou[^<]*|fast-track approval on the UK-RERA portal for residential & commercial layou[^<]*','fast-track approval on your state\'s RERA portal (MahaRERA, UP RERA, HRERA, K-RERA, Uttarakhand RERA and others) for residential and commercial projects.')
rep('before the UK-RERA Authority &amp; Adjudicating Officer','before the state RERA Authority &amp; Adjudicating Officer') if 'before the UK-RERA Authority &amp; Adjudicating Officer' in t else rep('before the UK-RERA Authority & Adjudicating Officer','before the state RERA Authority & Adjudicating Officer')
rep('Agent Registration Certificates across all Uttarakhand districts.','Agent Registration Certificates in every state where you sell.')
rep('Filing with UK-RERA Authority','Filing with the State RERA Authority')
rep('before UK-RERA authorities in case of commission','before state RERA authorities in case of commission')
rep('Advisory Before UK-RERA Authority','Advisory Before State RERA Authorities')
rex(r'issued to District Magistrates \(DM\) across Haldwani, Dehradun[^<]*','issued to the district revenue authorities, in any state.')
# ---------- CALCULATORS
rep('UK-RERA Project Fee, Agent Fee & Delay Interest Calculators','State-wise RERA Fee, Agent Fee &amp; Delay Interest Calculators')
rep('Real-time estimates based on current UK-RERA fee and interest norms.','Choose your state: estimates use the fees notified in that state\'s RERA Rules.')
calc_state=('''
            <div class="max-w-xl mx-auto mb-10 text-center">
                <label for="calcState" class="block text-sm font-bold text-white mb-2"><i class="fa-solid fa-map-location-dot text-gold-400"></i> Select State / UT for the calculators</label>
                <select id="calcState" onchange="onCalcStateChange()" class="w-full bg-slate-900 border border-slate-700 rounded-lg p-3 text-slate-200 text-sm">'''+
''.join('<option value="%s"%s>%s</option>'%(s['slug'],' selected' if s['slug']=='uttarakhand' else '',html.escape(s['name'])) for s in states_sorted)+
'''</select>
                <p id="calcSource" class="text-[11px] text-slate-400 mt-2"></p>
            </div>
''')
rex(r'(<p class="text-slate-400 mt-2 text-sm">Choose your state:[^<]*</p>\s*</div>)', lambda m: m.group(1)+calc_state)
rep('<span class="text-xs text-gold-400">UK-RERA Official Fee Breakdown</span>','<span class="text-xs text-gold-400" id="calcFeeSub">Official Fee Breakdown</span>')
rep('<span class="text-xs text-gold-400">UK-RERA Agent Registration &amp; Renewal Fee</span>','<span class="text-xs text-gold-400" id="calcAgentSub">Agent Registration &amp; Renewal Fee</span>')
rep('<span>Govt. UK-RERA Fee:</span>','<span>Govt. RERA Fee:</span>')
rep('<span>Renewal Validity:</span><span class="font-bold text-gold-400">5 Years</span>','<span>Validity:</span><span id="outAgentValidity" class="font-bold text-gold-400">5 Years</span>')
rep('<span>Interest Rate (SBI MCLR + 2%):</span>','<span id="outRateLabel">Interest Rate (SBI MCLR + 2%):</span>')
rep('<span>Estimated Approval Timeline:</span>','<span>Statutory Approval Timeline:</span>')
rep('21 to 30 Days','30 Days (Section 5)')
# ---------- DISTRICT FINDER -> STATE FINDER
groups={}
for s in states: groups.setdefault(s['region'],[]).append(s)
guides={'maharashtra','uttar-pradesh','haryana','uttarakhand'}
tiles=''
for reg in ["North","West","South","East","North-East","Central","Union Territories"]:
    for s in sorted(groups.get(reg,[]),key=lambda x:x['name']):
        href='/rera/%s/'%s['slug'] if s['slug'] in guides else '/rera/'
        tiles+='<a href="%s" class="state-tile"><span>%s</span><small>%s</small></a>'%(href,html.escape(s['name']),'State guide &rarr;' if s['slug'] in guides else html.escape(s.get('authority_short') or 'RERA'))
finder='''<section id="district-finder" class="py-20 bg-slate-900 border-b border-slate-800">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="text-center max-w-3xl mx-auto mb-10">
                <span class="sec-kicker">RERA Across India</span>
                <h2 class="sec-title text-3xl font-extrabold text-white sm:text-4xl">RERA Consultant for Every State &amp; Union Territory</h2>
                <p class="text-slate-400 mt-3 text-sm">MahaRERA, UP RERA, HRERA Gurugram &amp; Panchkula, K-RERA, TG RERA, GujRERA, TNRERA, Delhi RERA, Uttarakhand RERA and every other authority &mdash; registration, quarterly compliance, CA certificates, complaints and appeals under each state's own rules.</p>
            </div>
            <div class="state-grid">'''+tiles+'''</div>
            <div class="text-center mt-8"><a href="/rera/" class="kb-btn kb-btn-primary">View all state RERA guides &rarr;</a></div>
        </div>
    </section>'''
rex(r'<section id="district-finder".*?</section>', lambda m: finder)
rep('href="#district-finder" onclick="toggleMobileMenu()" class="block py-2 hover:text-gold-400 border-b border-slate-800">District Portal</a>','href="#district-finder" onclick="toggleMobileMenu()" class="block py-2 hover:text-gold-400 border-b border-slate-800">RERA by State</a>')
# ---------- FAQ SECTION
items=''
for i,(q,a) in enumerate(FAQS,1):
    items+='''
                <div class="bg-navy-900 border border-slate-800 rounded-xl overflow-hidden">
                    <button onclick="toggleFaq('faq%d')" class="w-full text-left p-5 text-sm font-bold text-white flex justify-between items-center hover:bg-slate-800/50 transition-all">
                        <span>%s</span>
                        <i id="faq%d-icon" class="fa-solid fa-chevron-down text-gold-400 transition-transform"></i>
                    </button>
                    <div id="faq%d" class="hidden p-5 pt-0 text-xs text-slate-300 leading-relaxed border-t border-slate-800/50">
                        %s
                    </div>
                </div>'''%(i,html.escape(q),i,i,html.escape(a))
rex(r'(<section id="faqs".*?<h2 class="sec-title text-3xl font-extrabold text-white">)Uttarakhand RERA Legal FAQs(</h2>.*?<div class="space-y-4">).*?(\s*</div>\s*</div>\s*</section>)', lambda m: m.group(1)+'RERA FAQs: Registration, Agents, QPR &amp; Complaints'+m.group(2)+items+m.group(3))
# ---------- REVIEWS, LINKEDIN, ACROSS-INDIA, FOOTER
rep('Trusted Across Uttarakhand','Trusted by Our Clients')
rep('CA, IP (IBBI), M.Com &middot; RERA Consultant, Dehradun','CA, IP (IBBI), M.Com &middot; RERA Consultant, India')
rep('<h2 class="kb-h2">RERA Compliance Across India</h2>','<h2 class="kb-h2">Explore RERA Services, State Guides &amp; News</h2>')
rep("<p class=\"kb-sub\">Beyond Uttarakhand, we handle RERA registration, quarterly updates, CA certificates and annual audits for promoters and agents in every state, under each state's own rules.</p>","<p class=\"kb-sub\">Detailed service pages, state-wise RERA guides and weekly RERA news from across India.</p>")
rex(r'(<!-- KEYWORD DENSE SEO CLOUD -->).*?(\n\s*<div class="flex flex-wrap justify-center gap-x-6)', lambda m: '''<!-- POPULAR RERA SERVICES (internal links) -->
            <div class="pt-8 border-t border-slate-800/80">
                <span class="text-gold-400 font-bold block mb-3 uppercase tracking-wider text-[11px]">Popular RERA Services Across India:</span>
                <div class="flex flex-wrap gap-2 text-[11px] text-slate-400 leading-loose">'''+''.join('<a href="%s" class="bg-navy-900 border border-slate-800 px-2.5 py-1 rounded hover:text-gold-400">%s</a>'%(u,l) for u,l in [
 ('/services/project-registration/','RERA project registration'),('/services/agent-registration/','RERA agent registration &amp; renewal'),('/services/quarterly-updates/','RERA QPR filing'),('/services/withdrawal-ca-certificate/','RERA Form 3 CA certificate'),('/services/annual-audit/','RERA annual audit (Form 5)'),('/services/registration-extension/','RERA registration extension'),('/services/complaints-appeals/','RERA complaint &amp; appeal'),('/rera/maharashtra/','MahaRERA consultant'),('/rera/uttar-pradesh/','UP RERA consultant'),('/rera/haryana/','Haryana RERA consultant'),('/rera/uttarakhand/','Uttarakhand RERA consultant'),('/knowledge/news/','RERA news India')])+'''</div>
            </div>
'''+m.group(2))
# ---------- LEAD FORM: District -> State
rep('<label class="block font-semibold text-slate-300 mb-1">District *</label>','<label class="block font-semibold text-slate-300 mb-1">State / UT *</label>')
rex(r'(<select id="leadDistrict"[^>]*>).*?</select>', lambda m: m.group(1)+opts+'</select>')
rep('Hello CA Mayank Tayal & Co.,\\n\\nNew RERA enquiry\\nName: ${name}\\nPhone: ${phone}\\nDistrict: ${district}','Hello CA Mayank Tayal & Co.,\\n\\nNew RERA enquiry\\nName: ${name}\\nPhone: ${phone}\\nState: ${district}')
# ---------- JS
rex(r"function switchDistrict\(district\) \{.*?\n        \}", lambda m: """function switchDistrict(district) {
            const heroText = document.getElementById('heroDistrictText');
            heroText.textContent = (district === 'all') ? 'India' : district;
            ['evalDistrict','leadDistrict'].forEach(function(id){ var el=document.getElementById(id); if(el && district!=='all') el.value = district; });
        }""")
rep("online filing with the UK-RERA Authority","online filing with the state RERA Authority")
rep("updated on the UK-RERA portal every quarter","updated on the state RERA portal every quarter")
rep("Registration with UK-RERA is mandatory","Registration with the state RERA authority is mandatory")
rep("<span class=\"chip-live\"><i></i> Uttarakhand RERA Experts</span>","<span class=\"chip-live\"><i></i> Pan-India RERA Experts</span>")
t=t.replace('UK-RERA','RERA')  # any leftover labels
# calculators: replace three functions with state-aware versions
rex(r"function calculateRegistrationFee\(\) \{.*?\n        \}", lambda m: """function calcStateKey(){ var s=document.getElementById('calcState'); return s ? s.value : 'uttarakhand'; }
        function calcStateName(){ var s=document.getElementById('calcState'); return s ? s.options[s.selectedIndex].text : 'Uttarakhand'; }
        function onCalcStateChange(){
            var st=(window.RERA_FEES||{})[calcStateKey()], src=document.getElementById('calcSource');
            if(src){ src.innerHTML = st ? ('Source: <a href="'+st.url+'" target="_blank" rel="noopener nofollow" style="text-decoration:underline">'+st.src+'</a>. Estimates only; confirm before filing.') : ('Fee data for '+calcStateName()+' is being verified from the official rules &mdash; ask us for the exact figure.'); }
            calculateRegistrationFee(); calculateAgentFee(); calculateDelayPenalty();
        }
        function calculateRegistrationFee() {
            const type = document.getElementById('calcProjectType').value;
            const area = parseFloat(document.getElementById('calcArea').value) || 0;
            const fmt = n => '₹' + Math.round(n).toLocaleString('en-IN');
            const r = window.reraProjectFee ? window.reraProjectFee(calcStateKey(), type, area) : null;
            document.getElementById('calcFeeSub').textContent = calcStateName() + ' RERA Fee Breakdown';
            if (!r) {
                document.getElementById('outGovtFee').textContent = 'Ask us';
                document.getElementById('outRateApplied').textContent = 'As per ' + calcStateName() + ' Rules';
                document.getElementById('outFeeCap').textContent = '—';
                return;
            }
            document.getElementById('outGovtFee').textContent = fmt(r.fee);
            document.getElementById('outRateApplied').textContent = r.rateText;
            document.getElementById('outFeeCap').textContent = r.cap ? fmt(r.cap) : 'No cap';
        }""")
rex(r"function calculateAgentFee\(\) \{.*?\n        \}", lambda m: """function calculateAgentFee() {
            const type = document.getElementById('calcAgentType').value;
            const svc = document.getElementById('calcAgentService').value;
            const st = (window.RERA_FEES||{})[calcStateKey()];
            document.getElementById('calcAgentSub').textContent = calcStateName() + ' Agent Registration & Renewal Fee';
            if (!st || !st.agent) {
                document.getElementById('outAgentFee').textContent = 'Ask us';
                document.getElementById('outAgentValidity').textContent = 'As per state rules';
                document.getElementById('outAgentWindow').textContent = 'Before expiry';
                return;
            }
            document.getElementById('outAgentFee').textContent = '₹' + st.agent[svc][type].toLocaleString('en-IN');
            document.getElementById('outAgentValidity').textContent = st.agent.validity;
            document.getElementById('outAgentWindow').textContent = svc === 'renewal' ? st.agent.window : 'Apply before facilitating any sale';
        }""")
rex(r"const rate = \(mclr \+ 2\) / 100;   // highest SBI MCLR \+ 2%\n\s*document.getElementById\('outBenchRate'\).textContent = \(mclr \+ 2\).toFixed\(2\) \+ '% p.a.';",
    """const stI = ((window.RERA_FEES||{})[calcStateKey()]||{}).interest;
            const margin = (stI && stI.margin != null) ? stI.margin : 2;
            const rate = (mclr + margin) / 100;
            var lbl=document.getElementById('outRateLabel'); if(lbl) lbl.textContent = 'Interest Rate (' + ((stI && stI.margin != null) ? ('SBI MCLR + ' + margin + '%') : 'SBI MCLR + 2%, typical') + '):';
            document.getElementById('outBenchRate').textContent = (mclr + margin).toFixed(2) + '% p.a.';""")
# include fee data script + init
rep('<link rel="stylesheet" href="/assets/kb.css">','<link rel="stylesheet" href="/assets/kb.css">\n<script src="/assets/rera-fees.js"></script>')
rep('</body>','<script>document.addEventListener("DOMContentLoaded",function(){try{onCalcStateChange();}catch(e){}});</script>\n</body>')
open(P,'w',encoding='utf-8').write(t)
print('ok', t.count('Uttarakhand'), t.count('Dehradun'))
