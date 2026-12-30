/* State-wise RERA fee data for the home page calculators.
   Each entry must come from the state's notified RERA Rules; add "src" (rules + rule numbers) and "url".
   project modes:
     flat      -> rate per sq m (rateAbove for land > 1000 sq m), optional min / cap
     per100    -> up to 1000 sq m: rate per sq m; above 1000 sq m: per100 rupees per 100 sq m or part (whole area)
   States not listed show "fee to be confirmed".                                                       */
window.RERA_STATES = [
 ["andhra-pradesh","Andhra Pradesh"],["arunachal-pradesh","Arunachal Pradesh"],["assam","Assam"],["bihar","Bihar"],["chhattisgarh","Chhattisgarh"],["goa","Goa"],["gujarat","Gujarat"],["haryana","Haryana"],["himachal-pradesh","Himachal Pradesh"],["jharkhand","Jharkhand"],["karnataka","Karnataka"],["kerala","Kerala"],["madhya-pradesh","Madhya Pradesh"],["maharashtra","Maharashtra"],["manipur","Manipur"],["meghalaya","Meghalaya"],["mizoram","Mizoram"],["nagaland","Nagaland"],["odisha","Odisha"],["punjab","Punjab"],["rajasthan","Rajasthan"],["sikkim","Sikkim"],["tamil-nadu","Tamil Nadu"],["telangana","Telangana"],["tripura","Tripura"],["uttar-pradesh","Uttar Pradesh"],["uttarakhand","Uttarakhand"],["west-bengal","West Bengal"],
 ["andaman-nicobar","Andaman & Nicobar Islands"],["chandigarh","Chandigarh"],["dnh-dd","Dadra & Nagar Haveli and Daman & Diu"],["delhi","Delhi"],["jammu-kashmir","Jammu & Kashmir"],["ladakh","Ladakh"],["lakshadweep","Lakshadweep"],["puducherry","Puducherry"]
];
window.RERA_FEES = {
  "uttarakhand": {
    src: "Uttarakhand Real Estate (Regulation and Development) (General) Rules, 2017 – Rules 3(3), 8(2), 10, 15",
    url: "https://highcourtofuttarakhand.gov.in/files/uttarakhand_real_estate_(Regulation_and_Development)_(General)_Rules,_2017.pdf",
    project: {
      group_housing: {mode:"flat", rate:10, cap:500000},
      mixed:         {mode:"flat", rate:15, cap:700000},
      commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1000000},
      plotted:       {mode:"flat", rate:5,  cap:200000}
    },
    agent: {registration:{individual:25000, other:250000}, renewal:{individual:5000, other:50000}, validity:"8 years (first registration); 5 years (renewal)", window:"At least 3 months before expiry"},
    interest: {margin:2, text:"SBI highest MCLR + 2% (Rule 15)"}
  },
  "uttar-pradesh": {
    src: "Uttar Pradesh Real Estate (Regulation and Development) Rules, 2016 – Rules 3(3), 9(2), 11(2)",
    url: "https://www.up-rera.in/pdf/rera.pdf",
    project: {
      group_housing: {mode:"per100", rate:10, per100:500},
      mixed:         {mode:"per100", rate:10, per100:500},
      plotted:       {mode:"per100", rate:10, per100:500},
      commercial:    {mode:"per100", rate:20, per100:1000}
    },
    agent: {registration:{individual:25000, other:250000}, renewal:{individual:5000, other:50000}, validity:"5 years (renewal)", window:"Before expiry of registration"},
    interest: {margin:null, text:"As prescribed in UP RERA Rules – confirm with us"}
  },
  "maharashtra": {
    src: "Maharashtra Real Estate (Regulation and Development) Rules, 2017 – Rules 3(5), 11(3), 13 (as amended 2019)",
    url: "https://maharera.maharashtra.gov.in",
    project: {
      group_housing: {mode:"flat", rate:10, min:10000, cap:1000000},
      mixed:         {mode:"flat", rate:10, min:10000, cap:1000000},
      commercial:    {mode:"flat", rate:10, min:10000, cap:1000000},
      plotted:       {mode:"flat", rate:5}
    },
    agent: {registration:{individual:10000, other:100000}, renewal:{individual:10000, other:100000}, validity:"5 years", window:"Before expiry of registration"},
    interest: {margin:2, text:"SBI highest MCLR + 2%"}
  },
  "karnataka": {
    src: "Karnataka Real Estate (Regulation and Development) Rules, 2017 – Rules 3(3), 9(2), 11(2)",
    url: "https://rera.karnataka.gov.in",
    project: {
      group_housing: {mode:"flat", rate:5,  rateAbove:10, cap:500000},
      mixed:         {mode:"flat", rate:10, rateAbove:15, cap:700000},
      commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1000000},
      plotted:       {mode:"flat", rate:5,  cap:200000}
    },
    agent: {registration:{individual:25000, other:200000}, renewal:{individual:5000, other:25000}, validity:"5 years", window:"Before expiry of registration"},
    interest: {margin:2, text:"SBI highest MCLR + 2%"}
  }
};

/* ---- more verified state data (rule numbers as notified) ---- */
Object.assign(window.RERA_FEES, {
  "haryana": {
    src: "Haryana Real Estate (Regulation and Development) Rules, 2017 – Rule 3(2) & Schedule I; Rules 9(2), 10(4), 11(2) & Schedule II",
    url: "https://haryanarera.gov.in",
    project: {
      group_housing: {mode:"flat", rate:10, note:"hyper/high potential zone; ₹5 in medium/low potential zones"},
      mixed:         {mode:"flat", rate:10, note:"hyper/high potential zone; ₹5 in medium/low potential zones"},
      plotted:       {mode:"flat", rate:10, note:"hyper/high potential zone; ₹5 in medium/low potential zones"},
      commercial:    {mode:"flat", rate:20, note:"hyper/high potential zone; ₹10 in medium/low potential zones"}
    },
    agent: {registration:{individual:25000, other:250000}, renewal:{individual:5000, other:50000}, validity:"5 years", window:"Before expiry of registration"},
    interest: {margin:2, text:"SBI highest MCLR + 2%"}
  },
  "telangana": {
    src: "Telangana Real Estate (Regulation and Development) Rules, 2017 (G.O.Ms.No.202) – Rules 3(3), 8(2), 9(4), 10(2)",
    url: "https://rera.telangana.gov.in",
    project: {
      group_housing: {mode:"flat", rate:5,  rateAbove:10, cap:500000},
      mixed:         {mode:"flat", rate:10, rateAbove:15, cap:700000},
      commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1000000},
      plotted:       {mode:"flat", rate:5,  cap:200000}
    },
    agent: {registration:{individual:10000, other:50000}, renewal:{individual:5000, other:25000}, validity:"5 years", window:"Before expiry of registration"},
    interest: {margin:2, text:"SBI highest MCLR + 2%"}
  },
  "rajasthan": {
    src: "Rajasthan Real Estate (Regulation and Development) Rules, 2017 – Rules 3(3), 10(2), 11(3), 12(2)",
    url: "https://rera.rajasthan.gov.in",
    project: {
      group_housing: {mode:"flat", rate:5,  rateAbove:10, cap:500000},
      mixed:         {mode:"flat", rate:10, rateAbove:15, cap:1000000},
      commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1000000},
      plotted:       {mode:"flat", rate:5,  cap:200000}
    },
    agent: {registration:{individual:10000, other:50000}, renewal:{individual:5000, other:25000}, validity:"5 years", window:"Before expiry of registration"},
    interest: {margin:2, text:"SBI highest MCLR + 2%"}
  },
  "tamil-nadu": {
    src: "Tamil Nadu Real Estate (Regulation and Development) Rules, 2017 – Rule 3(3) with TNRERA Regulation 5(i); Rules 11(2), 12(3), 13(2)",
    url: "https://rera.tn.gov.in",
    project: {
      group_housing: {mode:"flat", rate:20, note:"per sq m of FSI area; ₹10 where all units are under 60 sq m"},
      mixed:         {mode:"flat", rate:25, note:"per sq m of FSI area"},
      commercial:    {mode:"flat", rate:50, note:"per sq m of FSI area"},
      plotted:       {mode:"flat", rate:5,  note:"per sq m of plottable area"}
    },
    agent: {registration:{individual:25000, other:50000}, renewal:{individual:5000, other:50000}, validity:"5 years", window:"Before expiry of registration"},
    interest: {margin:2, text:"SBI highest MCLR + 2%"}
  },
  "west-bengal": {
    src: "West Bengal Real Estate (Regulation and Development) Rules, 2021 – Rules 3(3), 10(2), 11(3), 12(2)",
    url: "https://rera.wb.gov.in",
    project: {
      group_housing: {mode:"flat", rate:10, rateAbove:20},
      plotted:       {mode:"flat", rate:10, rateAbove:20},
      mixed:         {mode:"flat", rate:50, rateAbove:100, note:"commercial/other rate"},
      commercial:    {mode:"flat", rate:50, rateAbove:100}
    },
    agent: {registration:{individual:25000, other:250000}, renewal:{individual:5000, other:50000}, validity:"5 years", window:"Before expiry of registration"},
    interest: {margin:2, text:"SBI highest MCLR + 2%"}
  },
  "gujarat": {
    src: "Gujarat Real Estate (Regulation and Development) (General) Rules, 2017 – Rule 3(3) as substituted by Notification No. GH/V/116 of 2019 (31 Aug 2019); Rules 10(2), 11(3), 12",
    url: "https://udd.gujarat.gov.in/pdf/RERA/RULES/GH-V-82-2017-MIS-102017-328145-L.pdf",
    project: {
      group_housing: {mode:"flat", rate:8,  min:10000, cap:1000000, note:"₹8 per sq. m. of carpet area proposed (enter carpet area, not plot area), minimum ₹10,000"},
      mixed:         {mode:"flat", rate:15, min:12000, cap:1200000, note:"₹15 per sq. m. of carpet area proposed (enter carpet area, not plot area), minimum ₹12,000"},
      commercial:    {mode:"flat", rate:20, min:15000, cap:1500000, note:"₹20 per sq. m. of carpet area proposed (enter carpet area, not plot area), minimum ₹15,000"},
      plotted:       {mode:"flat", rate:10, min:5000,  cap:500000,  note:"₹10 per sq. m. of land proposed, minimum ₹5,000"}
    },
    agent: {registration:{individual:10000, other:50000}, renewal:{individual:5000, other:25000}, validity:"5 years", window:"At least 3 months before expiry"},
    interest: {margin:null, text:"Rule 16: same rate for promoter and allottee – confirm with us"}
  },
  "delhi": {
    src: "NCT of Delhi Real Estate (Regulation and Development) (General) Rules, 2016 (G.S.R. 1085(E), 24.11.2016) – Rules 3(3), 8(2), 9(4), 10, 15",
    url: "https://rera.delhi.gov.in",
    project: {
      group_housing: {mode:"flat", rate:5,  rateAbove:10, cap:500000},
      mixed:         {mode:"flat", rate:10, rateAbove:15, cap:700000},
      commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1000000},
      plotted:       {mode:"flat", rate:5,  cap:200000}
    },
    agent: {registration:{individual:10000, other:50000}, renewal:{individual:5000, other:25000}, validity:"5 years", window:"At least 3 months before expiry"},
    interest: {margin:2, text:"SBI highest MCLR + 2% (Rule 15)"}
  },
  "bihar": {
    src: "Bihar Real Estate (Regulation and Development) Rules, 2017 – Rules 3(3), 9(2), 10(4), 11, 17",
    url: "https://rera.bihar.gov.in/resources/staticpage/Bihar_RERA_Rules_2017.pdf",
    project: {
      group_housing: {mode:"flat", rate:5,  rateAbove:10, cap:500000},
      mixed:         {mode:"flat", rate:10, rateAbove:15, cap:700000},
      commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1000000},
      plotted:       {mode:"flat", rate:5,  cap:200000}
    },
    agent: {registration:{individual:10000, other:50000}, renewal:{individual:5000, other:25000}, validity:"5 years", window:"At least 3 months before expiry"},
    interest: {margin:null, text:"Rule 17: SBI lending rate + 2% – confirm with us"}
  },
  "goa": {
    src: "Goa Real Estate (Regulation and Development) (Registration of Projects, Agents, Rates of Interest and Disclosures on Website) Rules, 2017 – Rules 3(5), 11(3), 13, 18",
    url: "https://rera.goa.gov.in/Rules",
    project: {
      group_housing: {mode:"flat", rate:10, min:50000, cap:1000000},
      mixed:         {mode:"flat", rate:10, min:50000, cap:1000000},
      commercial:    {mode:"flat", rate:10, min:50000, cap:1000000},
      plotted:       {mode:"flat", rate:10, min:50000, cap:1000000}
    },
    agent: {registration:{individual:10000, other:100000}, renewal:{individual:10000, other:100000}, validity:"5 years", window:"At least 60 days before expiry"},
    interest: {margin:2, text:"SBI highest MCLR + 2% (Rule 18)"}
  },
  "meghalaya": {
    src: "Meghalaya Real Estate (Regulation and Development) (General) Rules, 2020 – Rules 3(3), 8(2), 10, 15",
    url: "https://megpns.gov.in/gazette/2020/02/27-02-20-IIA.pdf",
    project: {
      group_housing: {mode:"flat", rate:5,  rateAbove:10, cap:500000},
      mixed:         {mode:"flat", rate:10, rateAbove:15, cap:700000},
      commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1000000},
      plotted:       {mode:"flat", rate:5,  cap:200000}
    },
    agent: {registration:{individual:10000, other:50000}, renewal:{individual:5000, other:25000}, validity:"5 years", window:"At least 3 months before expiry"},
    interest: {margin:2, text:"SBI highest MCLR + 2% (Rule 15)"}
  },
  "tripura": {
    src: "Tripura Real Estate (Regulation and Development) (General) Rules, 2017 as amended in 2019 – Rules 3(3), 8(2), 10(2), 15",
    url: "https://rera.tripura.gov.in/sites/default/files/2025-08/Tripura%20Real%20Estate%20%28Regulation%20and%20Development%29%28General%29%20Rules%2C%202017_0_compressed_0.pdf",
    project: {
      group_housing: {mode:"flat", rate:5,  rateAbove:10, min:20000, cap:500000},
      mixed:         {mode:"flat", rate:10, rateAbove:15, min:20000, cap:700000},
      commercial:    {mode:"flat", rate:20, rateAbove:25, min:20000, cap:1000000},
      plotted:       {mode:"flat", rate:5,  min:20000, cap:200000}
    },
    agent: {registration:{individual:10000, other:50000}, renewal:{individual:5000, other:25000}, validity:"5 years", window:"At least 3 months before expiry"},
    interest: {margin:2, text:"SBI highest MCLR + 2% (Rule 15)"}
  },
  "lakshadweep": {
    src: "Lakshadweep Real Estate (Regulation and Development) (General) Rules, 2016 – Rules 3(3), 8(2), 9(4), 10, 15",
    url: "https://mohua.gov.in/upload/uploadfiles/files/5Lakshadweep_General_Rules_2016.pdf",
    project: {
      group_housing: {mode:"flat", rate:5,  rateAbove:10, cap:500000},
      mixed:         {mode:"flat", rate:10, rateAbove:15, cap:700000},
      commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1000000},
      plotted:       {mode:"flat", rate:5,  cap:200000}
    },
    agent: {registration:{individual:10000, other:50000}, renewal:{individual:5000, other:25000}, validity:"5 years", window:"At least 3 months before expiry"},
    interest: {margin:2, text:"SBI highest MCLR + 2% (Rule 15)"}
  },
  "dnh-dd": {
    src: "Daman and Diu / Dadra and Nagar Haveli Real Estate (Regulation and Development) (General) Rules, 2016 – Rules 3(3), 8(2), 9(4), 10, 15",
    url: "https://future.indiankanoon.org/doc/31586395/",
    project: {
      group_housing: {mode:"flat", rate:5,  rateAbove:10, cap:500000},
      mixed:         {mode:"flat", rate:10, rateAbove:15, cap:700000},
      commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1000000},
      plotted:       {mode:"flat", rate:5,  cap:200000}
    },
    agent: {registration:{individual:10000, other:50000}, renewal:{individual:5000, other:25000}, validity:"5 years", window:"At least 3 months before expiry"},
    interest: {margin:2, text:"SBI highest MCLR + 2% (Rule 15)"}
  },
  "puducherry": {
    src: "Puducherry Real Estate (Regulation and Development) (General) Rules, 2017 – Rules 3(3), 8(2), 10(2), 15 (fee on total plinth area; rate band set by land area)",
    url: "https://styandptg.py.gov.in/2017/July/EXTRAORDINARYPART-II/1/45-PART-II%20No%2045%20dated%2020-7-2017.pdf",
    project: {
      group_housing: {mode:"flat", rate:5,  rateAbove:10, cap:500000,  note:"fee on total plinth area; rate band set by land area – confirm with us"},
      mixed:         {mode:"flat", rate:10, rateAbove:15, cap:750000,  note:"fee on total plinth area; rate band set by land area – confirm with us"},
      commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1250000, note:"fee on total plinth area; rate band set by land area – confirm with us"},
      plotted:       {mode:"flat", rate:5,  cap:200000}
    },
    agent: {registration:{individual:10000, other:50000}, renewal:{individual:5000, other:25000}, validity:"5 years", window:"At least 3 months before expiry"},
    interest: {margin:2, text:"SBI highest MCLR + 2% (Rule 15)"}
  },
  "jharkhand": {
    src: "Jharkhand Real Estate (Regulation and Development) Rules, 2017 – Rules 3(3), 10(2), 12(2), 17",
    url: "https://www.casemine.com/act/in/5f5f11159fca195c05ccdef3",
    project: {
      group_housing: {mode:"flat", rate:5,  rateAbove:10, cap:500000},
      mixed:         {mode:"flat", rate:10, rateAbove:15, cap:700000},
      commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1000000},
      plotted:       {mode:"flat", rate:5,  cap:200000}
    },
    agent: {registration:{individual:25000, other:250000}, renewal:{individual:5000, other:50000}, validity:"10 years (renewal 5 years)", window:"At least 3 months before expiry"},
    interest: {margin:2, text:"SBI highest MCLR + 2% (Rule 17)"}
  }
});
/* Model Rules structure followed by many states – used as an INDICATIVE estimate where a state's own figures are not yet verified */
window.RERA_MODEL = {
  src: "Indicative: standard Model Rules rate structure followed by many states. This state's notified figures may differ – we confirm the exact fee before filing.",
  project: {
    group_housing: {mode:"flat", rate:5,  rateAbove:10, cap:500000},
    mixed:         {mode:"flat", rate:10, rateAbove:15, cap:700000},
    commercial:    {mode:"flat", rate:20, rateAbove:25, cap:1000000},
    plotted:       {mode:"flat", rate:5,  cap:200000}
  },
  agent: {registration:{individual:25000, other:250000}, renewal:{individual:5000, other:50000}, validity:"5 years (typical)", window:"Before expiry of registration"},
  interest: {margin:2, text:"SBI highest MCLR + 2% (typical)"}
};

window.reraStateData = function(stateKey){
  var st = window.RERA_FEES[stateKey], m = window.RERA_MODEL;
  if (!st) return {project:m.project, agent:m.agent, interest:m.interest, src:m.src, url:null, indicative:true, indicativeAgent:true};
  return {project: st.project || m.project, agent: st.agent || m.agent, interest: st.interest || m.interest,
          src: st.src, url: st.url, indicative: !st.project || !!st.indicativeProject, indicativeAgent: !st.agent};
};
window.reraProjectFee = function(stateKey, type, area){
  var d = window.reraStateData(stateKey), r = d.project[type]; if(!r) return null;
  var fee, rateText;
  if (r.mode === "per100") {
    if (area <= 1000) { fee = area * r.rate; rateText = "₹" + r.rate + " / sq. m. (up to 1,000 sq. m.)"; }
    else { fee = Math.ceil(area / 100) * r.per100; rateText = "₹" + r.per100.toLocaleString("en-IN") + " per 100 sq. m."; }
  } else {
    var rate = (r.rateAbove && area > 1000) ? r.rateAbove : r.rate;
    fee = area * rate; rateText = "₹" + rate + " / sq. m.";
    if (r.min) fee = Math.max(fee, r.min);
  }
  if (r.cap) fee = Math.min(fee, r.cap);
  return {fee: fee, rateText: rateText, cap: r.cap || null, note: r.note || "", indicative: d.indicative};
};
