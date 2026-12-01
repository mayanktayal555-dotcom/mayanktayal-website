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
    agent: {registration:{individual:25000, other:250000}, renewal:{individual:5000, other:50000}, validity:"5 years (renewal)", window:"At least 3 months before expiry"},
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
window.reraProjectFee = function(stateKey, type, area){
  var st = window.RERA_FEES[stateKey]; if(!st || !st.project || !st.project[type]) return null;
  var r = st.project[type], fee, rateText;
  if (r.mode === "per100") {
    if (area <= 1000) { fee = area * r.rate; rateText = "₹" + r.rate + " / sq. m. (up to 1,000 sq. m.)"; }
    else { fee = Math.ceil(area / 100) * r.per100; rateText = "₹" + r.per100.toLocaleString("en-IN") + " per 100 sq. m. (above 1,000 sq. m.)"; }
  } else {
    var rate = (r.rateAbove && area > 1000) ? r.rateAbove : r.rate;
    fee = area * rate; rateText = "₹" + rate + " / sq. m.";
    if (r.min) fee = Math.max(fee, r.min);
  }
  if (r.cap) fee = Math.min(fee, r.cap);
  return {fee: fee, rateText: rateText, cap: r.cap || null};
};
