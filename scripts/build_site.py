"""Build the static GitHub Pages site into docs/.
Usage: python3 scripts/build_site.py docs docs/assets/mock.json quiz/quiz.json
Content lives in this file; edit it, rebuild, commit."""
import json, html, os, sys

OUT, MOCK, QUIZ = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8")), json.load(open(sys.argv[3], encoding="utf-8"))
ASOF = "14 Dec 2026"
esc = html.escape

def L(): return '<span class="tag t-l" title="Strong inference, not stated word for word in a rule">Likely</span>'
def G(): return '<span class="tag t-g" title="Estimate: verify before relying on it">Estimate</span>'
def a(url, text): return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'

S = {
 "oct24": "https://www.sebi.gov.in/legal/circulars/oct-2024/association-of-persons-regulated-by-the-board-and-their-agents-with-certain-persons_87837.html",
 "jan25": "https://www.sebi.gov.in/legal/circulars/jan-2025/details-clarifications-on-provisions-related-to-association-of-persons-regulated-by-the-board-miis-and-their-agents-with-persons-engaged-in-prohibited-activities_91356.html",
 "may26": "https://taxguru.in/sebi/norms-sharing-usage-price-data-educational-purposes.html",
 "iaregs": "https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1785912187595.pdf",
 "raregs": "https://www.sebi.gov.in/sebi_data/attachdocs/oct-2026/1792127227860.pdf",
 "iafaq": "https://www.sebi.gov.in/sebi_data/faqfiles/aug-2025/1755174193178.pdf",
 "ia25": "https://www.sebi.gov.in/legal/regulations/nov-2025/securities-and-exchange-board-of-india-investment-advisers-second-amendment-regulations-2025_97960.html",
 "dec24": "https://www.theweek.in/wire-updates/business/2024/12/17/dcm107-biz-sebi-investment-advisers.html",
 "iamc": "https://www.taxmann.com/post/blog/sebi-master-circular-for-investment-advisers-fees-aua-disclosures/",
 "ramc": "https://taxguru.in/wp-content/uploads/2026/02/SEBI-Consolidates-Research-Analyst-Rules-Through-Master-Circular.pdf",
 "adv": "https://taxguru.in/sebi/sebi-relaxes-advance-fee-rules-investment-advisers-research-analysts.html",
 "smp": "https://www.sebi.gov.in/legal/circulars/feb-2026/ease-of-doing-investment-eodi-disclosure-of-registered-name-and-registration-number-by-sebi-regulated-entities-and-their-agents-on-social-media-platforms-smps-_100005.html",
 "parrva": "https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1785760104221.pdf",
 "cac": "https://foxmandal.in/?p=62233",
 "second": "https://www.sebi.gov.in/legal/circulars/oct-2025/ease-of-doing-business-measures-enabling-investment-advisers-ias-to-provide-second-opinion-to-clients-on-assets-under-pre-existing-distribution-arrangement_97555.html",
 "mf26": "https://www.sebi.gov.in/legal/regulations/jan-2026/securities-and-exchange-board-of-india-mutual-funds-regulations-2026_99173.html",
 "sathe": "https://www.livelawbiz.com/securities-law/sebi/securities-and-exchange-board-of-india-orders-avadhut-sathe-trading-academy-refund-546-crore-investors-imposes-11-crore-penalty-555837",
 "ra26": "https://www.corplawupdates.in/updates/sebi-research-analyst-call-recording-relaxation-institutional-clients-2026-2",
 "basl": "https://www.lexibox.in/ia/framework-for-membership-of-registered-investment-advisers-with-bse-administration-supervision-ltd-basl/",
 "nismguide": "https://www.nism.ac.in/revamp-nism/sebi-regulations/how-to-become-a-sebi-registered-investment-advisor-step-by-step-guide/",
 "nismportal": "https://certifications.nism.ac.in/",
 "nismstudy": "https://api.nism.ac.in/cmp/",
 "bseportal": "https://membershipraia.bseindia.com/",
 "webinar": "https://www.youtube.com/live/ezlVUGNid4M",
 "nismxa": "https://www.nism.ac.in/revamp-nism/investment-adviser-level-1/",
 "nismxa_ann": "https://nism.ac.in/wp-content/uploads/2024/12/NISM-Series-X-A-Investment-Adviser-Level-1-Annexure-1.pdf",
 "nismxb": "https://www.nism.ac.in/revamp-nism/investment-advisors-level-2/",
 "nismxc": "https://www.nism.ac.in/revamp-nism/frequently-asked-questions-investment-adviser-certification-renewal-examination/",
 "nismxv": "https://www.nism.ac.in/revamp-nism/research-analyst-certification-examination/",
 "nismva": "https://nism.ac.in/mutual-fund-distributors",
 "nismcerts": "https://nism.ac.in/nism-certifications-2",
 "amfi": "https://amfiindia.com/revised-arn-euin-registration",
 "rss": "https://www.sebi.gov.in/rss.html",
 "t133": "https://taxguru.in/sebi/sebi-flags-1-33-lakh-misleading-posts-due-finfluencer-misuse-social-media.html",
 "t120": "https://www.tribuneindia.com/news/ai-tools/sebi-removes-1-2-lakh-misleading-finfluencer-posts-deploys-ai-sudarshan-chairman",
 "t70": "https://www.business-standard.com/amp/markets/news/unregistered-advisors-a-threat-70k-misleading-posts-removed-narayan-125032100779_1.html",
 "meta": "https://www.storyboard18.com/social-media/meta-cracks-down-on-finfluencer-fraud-with-mandatory-sebi-verification-for-investment-ads-72424.htm",
 "gads": "https://www.medianama.com/2025/07/223-meta-sebi-verification-indian-investment-ads/",
 "g26": "https://www.mondaq.com/india/financial-services/1769464/safeguarding-indias-retail-investors-in-the-age-of-finfluencers",
 "asci23": "https://business.outlookindia.com/news/finfluencers-must-disclose-sebi-registration-number-qualifications-on-social-media-and-other-platforms-asci-news-311624",
 "asci25": "https://www.campaignindia.in/article/influencers-credentials-please-asci-draws-the-line-on-advice/502204",
 "cfa26": "https://www.someshrenganathan.com/2026/12/Research-Analysts-and-Finfluencers.html",
}

NAV = [("index.html","Home"),("what-to-say.html","What to say"),("channel-safety.html","Channel safety"),
       ("get-registered.html","Get registered"),("learn.html","Study & tests"),("stay-updated.html","Stay updated")]
LEARN = {"learn.html","quiz.html","mock-test.html"}

def page(fname, title, desc, body, js=""):
    cur = "learn.html" if fname in LEARN else fname
    nav = "".join(f'<a href="{h}"' + (' aria-current="page"' if h==cur else "") + f'>{t}</a>' for h,t in NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · SEBI handbook for fund-review creators</title>
<meta name="claude:search" content="A handbook website for Indian mutual fund review creators on staying within SEBI rules: what to say with and without registration, channel safety, how to apply for Investment Adviser registration with timeline and one-time versus recurring costs, a study plan, a quiz and a timed mock test. Clean white layout with mint accents.">
<meta name="description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='%23b8f5d0'/><path d='M9 17l5 5 9-11' stroke='%230c3d22' stroke-width='3.5' fill='none' stroke-linecap='round' stroke-linejoin='round'/></svg>">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap">
<a class="brand" href="index.html"><i>✓</i>SEBI handbook for fund-review creators</a>
<nav class="main" aria-label="Main">{nav}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site"><div class="wrap">
<div><p><strong>Research, not legal advice.</strong> Rules as of {ASOF}. Facts with no tag come from the linked rule or official source. {L()} marks a strong inference and {G()} an estimate, so verify those before you rely on them. Confirm anything you act on with a securities lawyer.</p>
<p><a href="https://github.com/ai-for-decision/SEBI-IA" target="_blank" rel="noopener">Source on GitHub</a></p></div>
<nav aria-label="Footer"><a href="sources.html">All sources</a><a href="get-registered.html#apply">How to apply</a><a href="get-registered.html#costs">Costs</a><a href="quiz.html">Quiz</a><a href="mock-test.html">Mock test</a></nav>
</div></footer>
<script>{{
document.querySelectorAll(".copy").forEach(b=>b.addEventListener("click",()=>{{const t=b.parentElement.querySelector("code").innerText;navigator.clipboard?.writeText(t).then(()=>{{b.textContent="Copied";setTimeout(()=>b.textContent="Copy",1500)}}).catch(()=>{{}})}}));
const sn=[...document.querySelectorAll(".subnav a[href^='#']")];
if(sn.length&&"IntersectionObserver" in window){{const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting)sn.forEach(x=>x.classList.toggle("on",x.getAttribute("href")==="#"+e.target.id))}}),{{rootMargin:"-45% 0px -50% 0px"}});sn.forEach(x=>{{const t=document.querySelector(x.getAttribute("href"));t&&io.observe(t)}})}}
}}</script>
{js}
</body>
</html>"""

def table(headers, rows, cls="stack", num=()):
    th = "".join(f'<th scope="col"{" class=num" if i in num else ""}>{h}</th>' for i,h in enumerate(headers))
    def strip(h): import re; return re.sub("<[^>]+>","",h)
    trs = "".join("<tr>"+"".join(f'<td data-l="{esc(strip(headers[i]))}"{" class=num" if i in num else ""}>{c}</td>' for i,c in enumerate(r))+"</tr>" for r in rows)
    return f'<div class="tbl scroll"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'

def tpl(text): return f'<pre class="tpl"><button class="btn sm ghost copy" type="button">Copy</button><code>{esc(text)}</code></pre>'
def subnav(items): return '<nav class="subnav" aria-label="On this page"><div class="wrap">'+"".join(f'<a href="{h}">{t}</a>' for h,t in items)+"</div></nav>"
def learnnav(cur): return '<nav class="subnav" aria-label="Study and tests"><div class="wrap">'+"".join(f'<a href="{h}"'+(' class="on" aria-current="page"' if h==cur else "")+f'>{t}</a>' for h,t in [("learn.html","Study plan"),("quiz.html","Quiz · 15 questions"),("mock-test.html","Mock test · 50 marks")])+"</div></nav>"
def block(id_, h2, intro, inner): return f'<section class="block" id="{id_}"><div class="wrap"><div class="head"><h2>{h2}</h2>{f"<p>{intro}</p>" if intro else ""}</div>{inner}</div></section>'

P = {}

# ================= HOME =================
P["index.html"] = ("Home","Stay within SEBI rules as a mutual fund review creator: what to say, channel safety, how to apply for IA registration, costs, timeline, quiz and mock test.", f"""
<div class="wrap hero">
<div class="split">
<div>
<span class="kicker">For creators who review Indian mutual funds</span>
<h1>Talk about funds without crossing SEBI's line.</h1>
<p class="lede">Describe what funds did and you can publish today. Tell viewers what to do and you need registration. This site covers both, plus the path to becoming a SEBI-registered Investment Adviser.</p>
<p style="margin-top:22px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="what-to-say.html">What can I say?</a><a class="btn ghost" href="get-registered.html#apply">How to apply</a></p>
</div>
<div class="field">
<div class="small" style="font-weight:600">Your path to Investment Adviser</div>
<div class="big">4–7<span style="font-size:.4em;letter-spacing:0"> months</span></div>
<div class="small">about ₹1.5–2.5 lakh in year one, ₹1 lakh of it a deposit you keep {G()}</div>
<ol class="path">
<li><b>1</b><span>Clean up content</span><span>weeks 0–2</span></li>
<li><b>2</b><span>Pass NISM X-A and X-B</span><span>weeks 2–12</span></li>
<li><b>3</b><span>Deposit and apply on BSE's portal</span><span>weeks 12–14</span></li>
<li><b>4</b><span>Approval, then go live</span><span>weeks 14–26</span></li>
</ol>
</div>
</div>
</div>

{block("start","Go straight to","",f'''<div class="tiles">
<a class="tile" href="what-to-say.html"><h3>What to say</h3><p>Phrases, scripts and disclaimers, with and without registration</p></a>
<a class="tile" href="channel-safety.html"><h3>Channel safety</h3><p>Content tiers and how takedowns actually happen</p></a>
<a class="tile" href="get-registered.html#apply"><h3>How to apply</h3><p>Eight steps, with the official portals linked</p></a>
<a class="tile" href="get-registered.html#timeline"><h3>Timeline</h3><p>Week by week from zero to registered</p></a>
<a class="tile" href="get-registered.html#costs"><h3>Costs: one-time vs recurring</h3><p>Calculator for deposit, fees and renewals</p></a>
<a class="tile" href="quiz.html"><h3>Quiz</h3><p>15 questions with hints, about 10 minutes</p></a>
<a class="tile" href="mock-test.html"><h3>Mock test</h3><p>50 marks, 60 minutes, negative marking</p></a>
<a class="tile" href="stay-updated.html"><h3>Stay updated</h3><p>A 20-minute weekly routine and the rule timeline</p></a>
</div>''')}

{block("rules","The rules in four lines","",f'''<ol class="steps">
<li><div><h3>Describe, don't direct</h3><p>Reporting what a fund disclosed is defensible. Telling viewers to buy, sell, hold, switch or exit needs registration. {L()}</p></div></li>
<li><div><h3>Keep prices more than 30 days old</h3><p>Since 1 Jul 2026, an unregistered "educator" must not name a security next to the last 30 days of prices in a way that implies a view. The limit used to be three months. {a(S["may26"],"Read the change")}</p></div></li>
<li><div><h3>No return claims, ever</h3><p>"My picks beat Fund X" is one of the two prohibited activities, along with advice. {a(S["oct24"],"SEBI circular, 22 Oct 2024")}</p></div></li>
<li><div><h3>Labels don't protect you</h3><p>In its 23 Oct 2026 order, SEBI treated "education" courses as unregistered advice: a ₹546.17 crore refund plus ₹11.5 crore in penalties. {a(S["sathe"],"Read the report")}</p></div></li>
</ol>''')}
""")

# ================= WHAT TO SAY =================
phr = [  # topic, unreg say, unreg avoid, registered
 ("Portfolio changes","\"In its October disclosure, the fund cut Infosys from 8% to 3%.\"","\"They're dumping IT, so should you.\"","A view is allowed: \"We think this raises the fund's risk; investors should review their allocation.\" Show your registration number and any holdings."),
 ("Returns and comparisons","\"1, 3 and 5-year returns were x%, y% and z% against the benchmark (AMFI, as of date).\"","\"Best fund of 2027\", \"top 5 to buy\", star ratings.","Compare and rank with reasoning. No superlatives or return assurances in ads from 7 Apr 2027."),
 ("Fund manager decisions","Grey zone: \"With hindsight, the exit came after a 20% fall. Here's what was public at the time.\"","\"They bought too late, so exit\", or a verdict next to recent price charts.","Allowed as research or opinion, with disclosures."),
 ("Buy / sell / hold / switch","Never about a named fund or stock.","\"Start a SIP in\", \"add on dips\", \"trim\", \"move to Fund Y\".","Allowed in general terms (\"for long-horizon investors…\"). Personalised advice only to onboarded clients."),
 ("Stocks inside portfolios","What the company is and why funds may hold it, with prices more than 30 days old.","Target prices, \"will rally\", recent charts with a view.","Research on listed stocks is allowed under the IA exemption from RA registration, with RA Chapter III disclosures."),
 ("Viewer questions","\"I can't comment on your holdings. Please speak to a SEBI-registered investment adviser.\"","\"Hold it\", \"exit\", \"good fund for you\".","Only after an agreement, KYC and risk profiling. A \"book a call\" link makes the post an ad."),
 ("Your track record","Never: \"my portfolio returned 40%\", P&L screenshots, \"my picks beat\".","Any return or performance claim. It is prohibited activity (ii).","Only past performance certified through PaRRVA."),
 ("What you call yourself","\"Creator\", \"educator\", \"I review fund disclosures\".","\"Adviser\", \"advisory\", \"wealth manager\", \"IFA\", \"analyst\", or implied SEBI approval.","\"SEBI Registered Investment Adviser\" with your number on every handle and post."),
 ("Sponsors and affiliates","Non-financial brands, disclosed as ads under ASCI rules.","AMC, broker, MFD or investing-app money or referral links. They can't associate with you.","No payments from product makers. An IA is paid only by clients."),
 ("Paid courses and memberships","Grey zone: pure concept teaching.","Fund or stock views inside paid products, the pattern in SEBI's Sathe order.","Advice fees are capped at ₹1.51 lakh per family per year, or 2.5% of AUA."),
 ("Ads and boosted posts","Not available for investment content without SEBI registration.","Boosting a fund-review reel is an investment ad.","Allowed after the platform verifies your SEBI registration."),
]
def lead(x):
    for pre,cls,lab in (("Grey zone: ","mid","Grey zone"),("Never about","no","Never"),("Never: ","no","Never"),("Not available","no","Not available")):
        if x.startswith(pre): return f'<span class="{cls}">{lab}</span> '+esc(x[len(pre):] if pre.endswith(": ") else x[len(pre):].lstrip() and x[len(lab):].strip(" :"))
    return '<span class="say">Say</span> '+esc(x)
cards_u = "".join(f'<article class="pc"><h3>{esc(t)}</h3><p>{lead(s)}</p><p><span class="no">Avoid</span> {esc(v)}</p></article>' for t,s,v,r in phr)
cards_r = "".join(f'<article class="pc"><h3>{esc(t)}</h3><p><span class="say">Registered IA</span> {esc(r)}</p></article>' for t,s,v,r in phr)

script_u = """[0:00] Disclaimer card, on screen 5+ seconds and spoken:
"I'm not SEBI-registered. This video describes publicly disclosed portfolio
data. It is not investment advice or a recommendation."

[0:10] Source and date
"Data: <AMC> portfolio disclosure for <month>, published <date>.
Returns: AMFI, as of <date>. Links below."

[0:30] What changed (facts only)
- New positions, exits, biggest increases and cuts by weight
- Cash, debt, gold/silver ETF and REIT/InvIT allocation, then vs now
- No price charts from the last 30 days next to named stocks

[4:00] Context from public sources
- What the AMC's factsheet or commentary says
- How it fits the scheme's mandate and category rules

[7:00] Questions an investor could ask (not answers)

[9:00] Recap without a verdict. Repeat the disclaimer."""
script_r = """[0:00] "<Registered name>, SEBI Registered Investment Adviser,
Reg. No. INA__________"  (required since 1 May 2026)

[0:05] Standard disclaimer + "I / my family hold <fund>: Yes/No"

[0:30] Facts, as in the unregistered version

[5:00] Our view, in general terms:
"For long-horizon equity investors, we think this change ...;
we'd review the fund at the next rebalance."

[9:00] Any call to action makes this an advertisement
(from 7 Apr 2027): no testimonials, no return promises,
PaRRVA-certified performance only, report within 3 working days."""
disc_u = "Not SEBI registered. This content explains publicly disclosed mutual fund portfolio data for education only. It is not investment advice, a recommendation, or an offer to buy or sell any security or fund. Past performance does not indicate future returns. Sources and dates are in the description. Please consult a SEBI-registered investment adviser before investing. I do / do not hold the funds discussed."
disc_r = "<Registered name> | SEBI Registered Investment Adviser | Reg. No. INA__________ | BASL Membership No. _____\nRegistration granted by SEBI, membership of BASL and certification from NISM in no way guarantee performance of the intermediary or provide any assurance of returns to investors. Investment in securities market are subject to market risks. Read all the related documents carefully before investing.\nDisclosure: I / my family hold [ ] the securities discussed. No compensation from any AMC, broker or issuer mentioned."
reply = "Thanks for asking! I can't comment on anyone's personal holdings. I'm not a SEBI-registered investment adviser, and this channel only explains publicly disclosed data. A SEBI-registered investment adviser can look at your full situation. You can check anyone's registration on SEBI's website."
checks = ["Every number has a source and an as-of date","No buy, sell, hold, switch, exit, \"start a SIP\" or \"add on dips\" about a named fund or stock","No ranking or \"best / top / must-have\" language","No price chart from the last 30 days next to a named security with any view","No claim about my own returns or picks","Disclaimer at the start (spoken and on screen), in the description and in the bio","Own holdings in discussed funds or stocks disclosed","No AMC, broker, MFD or investing-app sponsor, affiliate or referral link","Title and thumbnail don't imply a call (\"SELL NOW?!\")","Pinned comment repeats the disclaimer","Script, sources and final cut saved in the episode folder"]
plat = [("YouTube","Titles, thumbnails, live chat, community posts, Shorts without context","Disclaimer in the first 10 seconds and the description; pin it; moderate live chat"),
 ("Instagram","Reel captions, Story polls (\"Buy or sell?\"), DMs, boosted posts","Disclaimer in caption and bio; no polls on named funds; don't boost"),
 ("X and Threads","One-word replies that read as calls; quote-posts of charts","Reply with a fact and a source; no recent charts with names"),
 ("LinkedIn","\"DM me for a portfolio review\" before registration","Keep posts educational until you're registered"),
 ("Telegram and WhatsApp","Where SEBI has found most \"tips\" activity","Don't run fund or stock discussion groups before registering")]

P["what-to-say.html"] = ("What to say","Phrase bank, script templates, disclaimers and a pre-publish checklist for fund-review videos, with and without SEBI registration.", f"""
<div class="wrap hero"><span class="kicker">Scripts, phrases, disclaimers</span><h1>What you can say</h1>
<p class="lede">SEBI judges what content does, not what it calls itself. Unregistered, you can describe and explain. As a registered IA, you can also give a view, with disclosures.</p></div>
{subnav([("#phrases","Phrase bank"),("#rule30","30-day rule"),("#scripts","Script templates"),("#disclaimers","Disclaimers"),("#checklist","Pre-publish checklist"),("#platforms","By platform")])}
{block("phrases","Phrase bank","Pick your status to see what applies to you. The \"avoid\" items rest on the two prohibited activities in SEBI's "+a(S["oct24"],"22 Oct 2024 circular")+". Grey-zone items are "+L()+".",
f'''<div class="seg" role="group" aria-label="Registration status"><button type="button" id="b-u" aria-pressed="true">Not registered</button><button type="button" id="b-r" aria-pressed="false">Registered IA</button></div>
<div class="cards" id="c-u">{cards_u}</div><div class="cards" id="c-r" hidden>{cards_r}</div>''')}
{block("rule30","The 30-day price rule","",f'''<div class="note mint"><strong>Since 1 Jul 2026</strong>A person engaged solely in education should not use market price data from the preceding 30 days to name or display any security, including by code name, in a way that indicates its future price, advice or a recommendation. The limit used to be three months. {a(S["may26"],"Summary of the 8 May 2026 change")} · {a(S["jan25"],"Original FAQs, 29 Jan 2025")}</div>
<p style="max-width:72ch">For a monthly review published mid-month, show holdings and weights, not recent price charts. A 31-day-old price doesn't rescue "exit this fund": that is advice whatever the dates. {L()}</p>''')}
{block("scripts","Script templates for a monthly review","",f'''<div class="seg" role="group" aria-label="Script version"><button type="button" id="s-u" aria-pressed="true">Not registered</button><button type="button" id="s-r" aria-pressed="false">Registered IA</button></div>
<div style="margin-top:14px" id="t-u">{tpl(script_u)}</div><div style="margin-top:14px" id="t-r" hidden>{tpl(script_r)}</div>''')}
{block("disclaimers","Disclaimers","A disclaimer is necessary but not enough. It doesn't turn a recommendation into education. "+L(),
f'''<h3>Not registered: description, bio, pinned comment</h3>{tpl(disc_u)}
<h3>Registered IA: every handle and post</h3>{tpl(disc_r)}
<p class="small muted">The registered wording follows SEBI's standard disclaimer. Check the current master circular before you use it. {L()} The handle and post display rule is in the {a(S["smp"],"26 Feb 2026 social-media circular")}.</p>
<h3 style="margin-top:20px">Reply to "Should I buy / hold / exit?"</h3>{tpl(reply)}''')}
{block("checklist","Pre-publish checklist","Run it for every video, reel, thread and post.",
f'''<p class="small muted" id="ck-count" aria-live="polite">0 of {len(checks)} checked</p><ul class="checklist">{"".join(f'<li><label><input type="checkbox"><span>{esc(c)}</span></label></li>' for c in checks)}</ul>
<p style="margin-top:12px"><button class="btn sm ghost" type="button" id="ck-reset">Reset for next episode</button></p>''')}
{block("platforms","Platform by platform","",table(["Platform","Where risk hides","Do this"],[(f"<strong>{p}</strong>",esc(r),esc(d)) for p,r,d in plat]))}
""", """<script>{
const pair=(a,b,x,y)=>{const A=document.getElementById(a),B=document.getElementById(b),X=document.getElementById(x),Y=document.getElementById(y);
 A.onclick=()=>{A.setAttribute("aria-pressed","true");B.setAttribute("aria-pressed","false");X.hidden=false;Y.hidden=true};
 B.onclick=()=>{B.setAttribute("aria-pressed","true");A.setAttribute("aria-pressed","false");Y.hidden=false;X.hidden=true}};
pair("b-u","b-r","c-u","c-r");pair("s-u","s-r","t-u","t-r");
const boxes=[...document.querySelectorAll(".checklist input")],cnt=document.getElementById("ck-count");
const upd=()=>cnt.textContent=boxes.filter(b=>b.checked).length+" of "+boxes.length+" checked";
boxes.forEach(b=>b.addEventListener("change",upd));document.getElementById("ck-reset").onclick=()=>{boxes.forEach(b=>b.checked=false);upd()};
}</script>""")

# ================= CHANNEL SAFETY =================
P["channel-safety.html"] = ("Channel safety","Content tiers, how SEBI and platforms take down finfluencer content, and what to do if you're flagged.", f"""
<div class="wrap hero"><span class="kicker">Keeping channels up</span><h1>Stay clear of takedowns</h1>
<p class="lede">Takedowns target content that advises, recommends or claims returns without registration, or that misleads. Keep to green, rework amber, and leave red until you're registered.</p></div>
{subnav([("#tiers","Content tiers"),("#how","How enforcement works"),("#flagged","If you're flagged"),("#habits","Habits")])}
{block("tiers","Content tiers","Red items rest on the prohibited activities and platform ad rules. Amber items are judgment calls. "+L(), '''<div class="tiers">
<div class="tier g"><h3>Green: publish</h3><ul><li>Sourced portfolio changes and weights</li><li>Cash, gold, silver and REIT allocation</li><li>Returns vs benchmark from AMFI, dated</li><li>Concepts: expense ratio, categories, rolling returns</li><li>Prices more than 30 days old, with no view</li></ul></div>
<div class="tier a"><h3>Amber: rework first</h3><ul><li>Hindsight critique of manager timing</li><li>"Why might the manager have done this?"</li><li>Side-by-side comparisons without ranking</li><li>Paid courses on concepts</li><li>Any collaboration with a finance brand</li></ul></div>
<div class="tier r"><h3>Red: don't publish unregistered</h3><ul><li>Buy, sell, hold, switch or exit on a named fund or stock</li><li>"Top funds for 2027", ratings, model portfolios</li><li>Your own returns or picks</li><li>Recent charts with a view on the stock</li><li>AMC, broker or MFD sponsors or referral links</li><li>Boosted or paid investment ads</li></ul></div>
</div>''')}
{block("how","How enforcement works","",table(["Route","What happens","Scale and date"],[
 ("<strong>SEBI escalation to platforms</strong>","SEBI flags misleading securities content, and platforms remove it",f"1,33,000+ items escalated by 28 Feb 2026 ({a(S['t133'],'government reply')}); 1.2 lakh+ removed, per SEBI's chairman, Mar 2026 ({a(S['t120'],'ANI')}); 70,000 by Mar 2025 ({a(S['t70'],'PTI')})"),
 ("<strong>SEBI orders</strong>","Bans, refunds, impounding, penalties",f"Avadhut Sathe final order, 23 Oct 2026 ({a(S['sathe'],'LiveLaw')})"),
 ("<strong>Platform ad verification</strong>","Investment ads need verified SEBI registration",f"Meta from 31 Jul 2025 ({a(S['meta'],'Storyboard18')}); Google and YouTube India verification ({a(S['gads'],'MediaNama')})"),
 ("<strong>SEBI–Google partnership</strong>","Tracking unregistered finfluencer networks",f"Announced 25 Mar 2026 ({a(S['g26'],'Mondaq')}) {L()}"),
 ("<strong>ASCI</strong>","Paid promotions with technical advice need SEBI registration, displayed",f"{a(S['asci23'],'2023 rules')}, {a(S['asci25'],'refined Apr 2025')}"),
 ("<strong>Monitoring tools</strong>","SEBI's chairman described an AI tool; a government reply said none was deployed",f"Sources conflict, Mar 2026 {G()}"),
]))}
{block("flagged","If content is flagged or a notice arrives","These steps are good practice, not legal requirements. "+L(),'''<ol class="steps">
<li><div><h3>Don't delete in a panic</h3><p>Save the video, script and sources first. Deleting can look like concealment if SEBI asks later.</p></div></li>
<li><div><h3>Identify the process</h3><p>A platform strike, an ASCI complaint and a SEBI notice are separate processes with separate deadlines.</p></div></li>
<li><div><h3>Call a securities lawyer before replying to SEBI</h3><p>Replies to show-cause notices become part of the record.</p></div></li>
<li><div><h3>Fix the pattern, not just the post</h3><p>Re-run the checklist across your back catalogue, starting with your most-viewed videos.</p></div></li>
<li><div><h3>Appeal platform actions with your sources</h3><p>Show that the content is factual and sourced, and where the disclaimer appears.</p></div></li>
</ol>''')}
{block("habits","Habits that keep channels safe","",f'''<div class="cards">
<article class="pc"><h3>Episode folder</h3><p>Script, data files, source links and the final export. It's your evidence the content was factual.</p></article>
<article class="pc"><h3>Quarterly audit</h3><p>Titles, thumbnails and pinned comments drift. Check the 20 most-viewed videos every quarter.</p></article>
<article class="pc"><h3>Second channel</h3><p>An email newsletter of the same factual content is a backup audience. The same rules apply there.</p></article>
<article class="pc"><h3>No implied approval</h3><p>No SEBI logo, no "SEBI-compliant" badges, nothing suggesting endorsement.</p></article>
</div><p class="small muted" style="margin-top:14px">Context: a CFA Institute study found 6% of Indian finfluencers registered with SEBI in 2026, and a third gave explicit stock calls ({a(S["cfa26"],"summary")}). {L()}</p>''')}
""")

# ================= GET REGISTERED =================
comp = [
 ("Fits fund-review opinions","<strong>Yes</strong>","Yes","Partly: listed stocks only "+L(),"No "+L()),
 ("Paid advice","Up to 300 clients or ₹3 cr fees","No cap","Research only","Commission sales only"),
 ("Eligibility","Graduate or CFA charter + NISM X-A and X-B","Same, for principal officer and advice staff","Graduate or CFA charter + NISM XV","NISM V-A"),
 ("Deposit","₹1 lakh (up to 150 clients)","Same slabs","Same slabs","None"),
 ("SEBI fees","₹2,000 + ₹3,000","₹10,000 + ₹15,000","₹2,000 + ₹3,000","ARN ₹3,000 + GST"),
 ("Main catch","No distribution by you or your family to your clients","Group-level client segregation","Can't advise on MFs","Paid by the AMCs you review; can't be called an adviser"),
]
steps = [
 ("Check eligibility","A graduate degree in any discipline, or a CFA charter. No experience needed since Dec 2024.", [(S["ia25"],"Qualification rule (Nov 2025)")], "Free", "Day 1"),
 ("Register on NISM's portal and pass X-A","Create an account, choose a test centre and slot, pay online. The study material comes with enrolment.", [(S["nismportal"],"NISM certification portal"),(S["nismxa"],"X-A exam page"),(S["nismstudy"],"NISM study material")], "₹3,000", "Weeks 2–7"),
 ("Pass NISM X-B","150 marks, 3 hours, 60% to pass, 25% negative marking. Caselets carry 60 marks.", [(S["nismxb"],"X-B exam page")], "₹3,000", "Weeks 7–12"),
 ("Prepare documents and your operating kit","PAN or Aadhaar, address proof, degree and NISM certificates, CIBIL score, declarations. Plus a client agreement with MITC, risk profiling, advice records, grievance policy and website disclosures.", [(S["nismguide"],"NISM's checklist")], "₹25,000–75,000 if you hire help "+G(), "Weeks 10–14"),
 ("Open the deposit","₹1 lakh with a scheduled bank, with a lien marked to BSE as IAASB. A bigger client base means a bigger slab.", [(S["iafaq"],"SEBI IA FAQ (slabs)")], "₹1,00,000 (kept, not spent)", "Week 12"),
 ("Apply on BSE's portal","Register as a new member, verify your mobile and email, log in, and complete Form A across 12 tabs. Pay the non-refundable application fee, then answer BSE's observations.", [(S["bseportal"],"BSE IA portal"),(S["webinar"],"SEBI and BSE webinar")], "₹2,000", "Weeks 12–14"),
 ("Approval and fees","When BSE recommends you, SEBI asks for the registration fee and BSE's membership fee, then issues the certificate. NISM's guide quotes ₹13,000 for 5 years, which probably includes BSE fees; SEBI's FAQ lists ₹3,000.", [(S["iafaq"],"SEBI fee schedule"),(S["basl"],"BSE membership fees (2021)")], "₹3,000 + BSE fees "+L(), "Weeks 14–26 "+G()),
 ("Go live on your channels","Registered name and number on every handle and post. Standard disclaimer. Enrol with PaRRVA before quoting any performance.", [(S["smp"],"Social-media circular"),(S["parrva"],"PaRRVA circular")], "Free", "On grant"),
]
steps_html = "".join(f'<li><div><h3>{t}</h3><p>{d}</p><div class="meta"><span class="badge">{c}</span><span class="badge">{w}</span>{"".join(a(u,x) for u,x in links)}</div></div></li>' for t,d,links,c,w in steps)
gantt = [("Clean up content","now",0,2,""),("Legal consult","optional",0,2,""),("NISM X-A","study + exam",2,7,""),("NISM X-B","study + exam",7,12,""),
         ("Operating kit","documents, website",10,14,""),("Deposit + apply","BSE portal",12,14,""),("Review and approval","BSE, then SEBI",14,26,"est"),("Registered","go live",25.4,26,"mile")]
W = 26
gantt_html = '<div class="gantt">'+"".join(f'<div class="g-row"><div class="lab">{t}<small>{s}</small></div><div class="g-track"><div class="g-bar {c}" style="left:{x/W*100:.2f}%;width:{max((y-x)/W*100,3):.2f}%" title="Weeks {x:g}–{y:g}">{"" if c=="mile" else f"w{x:g}–{y:g}"}</div></div></div>' for t,s,x,y,c in gantt)+'<div class="g-axis"><div></div><div><span>Week 0</span><span>6</span><span>12</span><span>18</span><span>26</span></div></div></div>'
cost_rows = [
 ("NISM X-A exam","₹3,000","<span class='badge once'>One-time</span>","Renewed by X-C every 3 years"),
 ("NISM X-B exam","₹3,000","<span class='badge once'>One-time</span>",""),
 ("SEBI application fee","₹2,000","<span class='badge once'>One-time</span>","Non-refundable"),
 ("SEBI registration fee","₹3,000","<span class='badge cycle'>Every 5 years</span>","Then ₹1,000 per 5-year block"),
 ("BSE (IAASB) membership","₹6,000 + GST "+L(),"<span class='badge cycle'>Every 3 years</span>","Or ₹2,000 a year; 2021 BASL schedule, so verify"),
 ("Deposit (up to 150 clients)","₹1,00,000","<span class='badge dep'>Held, not spent</span>","₹2L for 151–300 clients, ₹5L to 1,000, ₹10L above"),
 ("NISM X-C renewal exam","₹2,500","<span class='badge cycle'>Every 3 years</span>","Keeps X-A and X-B valid"),
 ("Annual compliance audit","₹15,000–40,000 "+G(),"<span class='badge yearly'>Every year</span>",""),
 ("Legal consult","₹15,000–50,000 "+G(),"<span class='badge once'>One-time</span>","Optional but recommended"),
 ("Documents and website","₹25,000–75,000 "+G(),"<span class='badge once'>One-time</span>","Less if you do it yourself"),
]
combos = [("IA + RA, individual or partnership","<span class='say'>Allowed</span>","IA and RA Reg 9 provisos, from 16 Dec 2024"),
 ("IA publishing research, no RA licence","<span class='say'>Allowed</span>","RA Reg 3(1) proviso, if RA Chapter III is followed"),
 ("Individual IA + MF distribution","<span class='no'>Not allowed</span>","IA Reg 22(1)"),
 ("Family member as MFD to your clients","<span class='no'>Not allowed</span>","IA Reg 22(2)"),
 ("Company IA + group distributor","<span class='mid'>With segregation</span>","IA Reg 22(3): each client gets advice or distribution, not both"),
 ("Advising on clients' existing regular plans","<span class='say'>Allowed</span>",a(S["second"],"Second-opinion circular, Oct 2025")),
 ("Part-time IA + unrelated job","<span class='say'>Allowed, 75 clients</span>","Dec 2024 amendments")]
P["get-registered.html"] = ("Get registered","How to apply for SEBI Investment Adviser registration: steps with official portals, timeline, one-time and recurring costs with a calculator, and which registrations combine.", f"""
<div class="wrap hero"><span class="kicker">Becoming a SEBI-registered Investment Adviser</span><h1>Get registered</h1>
<p class="lede">An individual Investment Adviser registration covers public fund opinions now and paid advice later. {L()} Here's how to apply, how long it takes, and what it costs, once and every year.</p></div>
{subnav([("#which","Which registration"),("#apply","How to apply"),("#timeline","Timeline"),("#costs","Costs"),("#combine","Combining")])}
{block("which","Which registration","RA covers only exchange-listed securities, so it doesn't clearly cover \"exit this fund\" opinions. An MFD is paid by the AMCs you review. "+L(), table(["","Investment Adviser (individual)","IA (company/LLP)","Research Analyst","MF Distributor"],[(f"<strong>{r[0]}</strong>",)+r[1:] for r in comp])+f'<p class="small muted" style="margin-top:10px">Sources: {a(S["iaregs"],"IA Regulations")}, {a(S["iafaq"],"SEBI IA FAQ")}, {a(S["raregs"],"RA Regulations")}, {a(S["nismcerts"],"NISM fees")}, {a(S["amfi"],"AMFI ARN fees")}.</p>')}
{block("apply","How to apply","Eight steps, in order. The links go to the official portals.",f'<ol class="steps">{steps_html}</ol>')}
{block("timeline","Timeline","About 26 weeks from zero, with exams and paperwork overlapping. BSE and SEBI review time is an estimate. "+G(), gantt_html)}
{block("costs","Costs: one-time vs recurring","Choose your setup and the totals update. Deposits are held under lien and are not an expense.",f'''<div class="calc">
<form id="cf" onsubmit="return false">
<label>Who is registering<select id="ent"><option value="i">Individual</option><option value="c">Company or LLP</option></select></label>
<label>Clients at peak<select id="cl"><option value="100000">Up to 150 clients · ₹1 lakh deposit</option><option value="200000">151–300 · ₹2 lakh</option><option value="500000">301–1,000 · ₹5 lakh</option><option value="1000000">Over 1,000 · ₹10 lakh</option></select></label>
<label class="chk"><input type="checkbox" id="pro" checked> Hire a lawyer and get documents and a website made</label>
<label class="chk"><input type="checkbox" id="aud" checked> Use an external compliance auditor</label>
<p class="small muted" style="margin:0">Professional costs use the midpoint of estimated ranges. {G()}</p>
</form>
<div class="out" aria-live="polite">
<div class="kpis">
<div class="kpi hl"><span>Year one, cash out</span><b id="k1">–</b></div>
<div class="kpi"><span>Deposit held (refundable)</span><b id="k2">–</b></div>
<div class="kpi"><span>Average per year after</span><b id="k3">–</b></div>
<div class="kpi"><span>Five-year total, excl. deposit</span><b id="k4">–</b></div>
</div>
<div class="tbl scroll"><table><thead><tr><th>Item</th><th class="num">Amount</th><th>When</th></tr></thead><tbody id="ct"></tbody></table></div>
</div></div>
<h3 style="margin-top:28px">Every cost, and whether it recurs</h3>
{table(["Item","Amount","Recurring?","Notes"],cost_rows)}
<p class="small muted" style="margin-top:10px">Sources: {a(S["iafaq"],"SEBI IA FAQ")}, {a(S["nismcerts"],"NISM fees")}, {a(S["nismxc"],"NISM X-C")}, {a(S["basl"],"BASL membership schedule")}.</p>''')}
{block("combine","Combining registrations","",table(["Combination","Allowed?","Rule"],[(f"<strong>{x}</strong>",y,z) for x,y,z in combos]))}
""", """<script>{
const f=n=>"₹"+Math.round(n).toLocaleString("en-IN");
const ent=document.getElementById("ent"),cl=document.getElementById("cl"),pro=document.getElementById("pro"),aud=document.getElementById("aud"),ct=document.getElementById("ct");
function run(){
 const co=ent.value==="c",dep=+cl.value;
 const items=[["NISM X-A + X-B",6000,"Year 1"],["SEBI application",co?10000:2000,"Year 1"],["SEBI registration (5 yrs)",co?15000:3000,"Year 1"],["BSE membership (3 yrs, incl. GST)",(co?300000:6000)*1.18,"Year 1, then every 3 yrs"]];
 if(pro.checked)items.push(["Legal consult + documents + website",co?150000:82500,"Year 1"]);
 const audit=aud.checked?(co?60000:27500):0; if(audit)items.push(["Compliance audit",audit,"Every year"]);
 const y1=items.reduce((s,i)=>s+i[1],0);
 const bse=(co?300000:6000)*1.18, sebiRen=co?5000:1000;
 const perYr=audit+bse/3+2500/3+sebiRen/5;
 const five=y1+audit*4+bse+2500; // 2nd BSE block in year 4, X-C renewal in year 3
 document.getElementById("k1").textContent=f(y1);document.getElementById("k2").textContent=f(dep);
 document.getElementById("k3").textContent=f(perYr);document.getElementById("k4").textContent=f(five);
 ct.innerHTML=items.map(i=>"<tr><td>"+i[0]+"</td><td class='num'>"+f(i[1])+"</td><td>"+i[2]+"</td></tr>").join("")+"<tr><td>Deposit (held)</td><td class='num'>"+f(dep)+"</td><td>Held while registered</td></tr>";
}
[ent,cl,pro,aud].forEach(e=>e.addEventListener("change",run));run();
}</script>""")

# ================= LEARN =================
exams = [(a(S["nismxa"],"<strong>NISM X-A</strong>"),"Investment Adviser","100 Q, 2 hrs (Dec 2024 annexure; a 2025 pamphlet says 150 marks, 3 hrs) "+L(),"60%","25%","₹3,000"),
 (a(S["nismxb"],"<strong>NISM X-B</strong>"),"Investment Adviser","90 MCQs + 6 caselets, 150 marks, 3 hrs","60%","25%","₹3,000"),
 (a(S["nismxc"],"<strong>NISM X-C</strong>"),"IA renewal, every 3 yrs","~3 hrs video + 50 Q, 1 hr, online","50%","None","₹2,500"),
 (a(S["nismxv"],"<strong>NISM XV</strong>"),"Research Analyst (optional)","Syllabus revised 20 Jan 2026","60%","25%","₹1,500")]
weeks = [("1","Rules for your channel","Read What to say and Channel safety; audit your last 10 videos",'<a href="quiz.html">Quiz</a>, aim for 13/15'),
 ("2","IA framework","IA Regulations: Regs 2, 3, 7, 8, 13, 22; SEBI IA FAQ",'<a href="mock-test.html">Mock test</a> Section A'),
 ("3–6","NISM X-A","Workbook chapter by chapter, with end-of-chapter questions","NISM practice exam; book X-A"),
 ("7–10","NISM X-B","Workbook; practise caselets (60 of 150 marks)","NISM practice exam; book X-B"),
 ("11","Operating rules","IA master circular, ad code, PaRRVA, social-media rule","Mock test Section B"),
 ("12","Evaluation","Full mock test under exam conditions",'<a href="mock-test.html">30/50 to pass</a>')]
reading = [("IA Regulations, 2013 (consolidated)",S["iaregs"],"Media proviso, consideration, qualifications, deposit, conversion, segregation"),
 ("SEBI IA FAQ, Aug 2025",S["iafaq"],"Fees, deposit slabs, part-time IA, public appearances"),
 ("IA Master Circular, Feb 2026 (summary)",S["iamc"],"Fee caps, advance fees, MITC, risk profiling"),
 ("Association rules: Oct 2024 circular",S["oct24"],"The two prohibited activities"),
 ("Education FAQs, Jan 2025",S["jan25"],"Who counts as an educator"),
 ("30-day price lag, May 2026 (summary)",S["may26"],"The current price-data limit"),
 ("RA Regulations, 2014 (consolidated)",S["raregs"],"Listed-only scope, IA exemption, public appearances"),
 ("Social-media disclosure circular, Feb 2026",S["smp"],"Handle and post disclosures"),
 ("Common Advertisement Code (summary)",S["cac"],"Ads from 7 Apr 2027"),
 ("PaRRVA circular, Aug 2026",S["parrva"],"Certified past performance"),
 ("Avadhut Sathe order, Oct 2026 (report)",S["sathe"],"Where education ended and advice began"),
 ("NISM study material",S["nismstudy"],"Official workbooks")]
P["learn.html"] = ("Study plan","12-week plan to pass NISM X-A and X-B, exam formats, and a reading list in priority order.", f"""
{learnnav("learn.html")}
<div class="wrap hero"><span class="kicker">Getting it passed</span><h1>12 weeks to NISM X-A and X-B</h1>
<p class="lede">About 8–10 hours a week. {G()} The exams test financial planning and products. The creator rules on this site aren't in them, so study both.</p>
<p style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="{S['nismportal']}" target="_blank" rel="noopener">Book an exam on NISM's portal</a><a class="btn ghost" href="quiz.html">Take the quiz</a></p></div>
{block("exams","The exams","",table(["Exam","For","Format","Pass","Negative","Fee"],exams))}
{block("plan","Week by week","",table(["Weeks","Focus","Do","Check yourself"],[(f"<strong>{w}</strong>",x,y,z) for w,x,y,z in weeks]))}
{block("reading","Reading list, in order","", '<ol class="steps">'+"".join(f'<li><div><h3>{a(u,t)}</h3><p class="muted">{d}</p></div></li>' for t,u,d in reading)+"</ol>")}
{block("technique","Exam technique",L(),'''<div class="cards">
<article class="pc"><h3>Negative marking</h3><p>Wrong answers cost 25%. Skip a question unless you can narrow it to two options.</p></article>
<article class="pc"><h3>Caselets first in practice</h3><p>In X-B, caselets are 60 of 150 marks. Read each case once, then answer all five sub-questions.</p></article>
<article class="pc"><h3>Use the current workbook</h3><p>Fees, slabs and dates change. Learn them from the current edition, not old notes.</p></article>
</div>''')}
""")

# ================= QUIZ (one at a time) =================
P["quiz.html"] = ("Quiz","15-question quiz on SEBI rules for finance creators, one question at a time with hints and explanations.", f"""
{learnnav("quiz.html")}
<div class="wrap hero" style="padding-bottom:20px"><h1>Quick quiz</h1><p class="lede">15 questions, about 10 minutes. Aim for 13.</p></div>
<div class="wrap" style="padding-bottom:40px">
<div class="dots" id="dots" aria-label="Questions"></div>
<div class="qcard" id="card" aria-live="polite"></div>
</div>
""", f"""<script>{{
const D={json.dumps(QUIZ["questions"], ensure_ascii=False)};
const L="abcd",st=D.map(()=>null);let i=0;
const card=document.getElementById("card"),dots=document.getElementById("dots");
const e=s=>s.replace(/[&<>"']/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]));
function drawDots(){{dots.innerHTML=D.map((q,k)=>"<button type='button' data-k='"+k+"' class='"+(k===i?"cur ":"")+(st[k]===null?"":st[k]===q.answer?"ok":"bad")+"' aria-label='Question "+(k+1)+"'>"+(k+1)+"</button>").join("");
 dots.querySelectorAll("button").forEach(b=>b.onclick=()=>{{i=+b.dataset.k;draw()}})}}
function draw(){{
 const q=D[i],ans=st[i],done=st.every(x=>x!==null),score=st.filter((x,k)=>x===D[k].answer).length;
 if(i===D.length){{card.innerHTML="<h2>You scored "+score+" / "+D.length+"</h2><p>"+(score>=13?"Strong. Try the <a href='mock-test.html'>mock test</a> next.":score>=9?"Passable. Re-read <a href='what-to-say.html'>What to say</a> for the ones you missed.":"Re-read <a href='what-to-say.html'>What to say</a> and <a href='get-registered.html'>Get registered</a>, then try again.")+"</p><p class='muted small'>Tap a red number above to review a question.</p><div class='qnav'><button class='btn' type='button' id='again'>Start again</button></div>";
  document.getElementById("again").onclick=()=>{{st.fill(null);i=0;draw()}};drawDots();return}}
 card.innerHTML="<p class='small muted'>Question "+(i+1)+" of "+D.length+"</p><h2>"+e(q.prompt)+"</h2>"+q.options.map((o,k)=>"<button type='button' class='opt"+(ans===null?"":k===q.answer?" right":k===ans?" wrong":"")+"' data-k='"+k+"'"+(ans!==null?" disabled":"")+"><b>"+L[k]+"</b><span>"+e(o)+"</span></button>").join("")+
  (ans===null?"<p style='margin-top:10px'><button type='button' class='btn sm ghost' id='hint'>Show hint</button></p><div class='fb' id='hb' hidden>"+e(q.hint)+"</div>":"<div class='fb'><strong>"+(ans===q.answer?"Correct.":"Not quite. The answer is "+L[q.answer]+".")+"</strong> "+e(q.explanation)+"</div>")+
  "<div class='qnav'><button class='btn ghost' type='button' id='prev'"+(i===0?" disabled":"")+">Previous</button><button class='btn' type='button' id='next'"+(ans===null?" disabled":"")+">"+(i===D.length-1||done&&i===D.length-1?"See score":"Next")+"</button></div>";
 card.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{{st[i]=+b.dataset.k;draw()}});
 const h=document.getElementById("hint");if(h)h.onclick=()=>{{document.getElementById("hb").hidden=false;h.remove()}};
 document.getElementById("prev").onclick=()=>{{i--;draw()}};document.getElementById("next").onclick=()=>{{i++;draw()}};
 drawDots();
}}
draw();
}}</script>""")

# ================= MOCK TEST =================
P["mock-test.html"] = ("Mock test","Timed 50-mark mock test with negative marking, a question palette and full answer review.", f"""
{learnnav("mock-test.html")}
<div id="intro" class="wrap hero"><h1>Mock test</h1><p class="lede">Modelled on NISM X-B, but testing the rules on this site.</p>
<div class="kpis" style="max-width:640px;margin:18px 0 22px">
<div class="kpi"><span>Questions</span><b>40</b></div><div class="kpi"><span>Marks</span><b>50</b></div>
<div class="kpi"><span>Time</span><b>60 min</b></div><div class="kpi hl"><span>Pass mark</span><b>30</b></div></div>
<p class="muted" style="max-width:64ch">Section A: 30 multiple-choice questions, 1 mark each. Section B: 2 case studies with 5 questions each, 2 marks each. A wrong answer costs 25% of the question's marks. A skipped question scores 0.</p>
<p style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn" id="go" type="button">Start timed test</button><button class="btn ghost" id="practice" type="button">Practice, no timer</button></p></div>
<div class="testbar" id="tb" hidden><div class="wrap"><span class="timer" id="timer">60:00</span><div class="bar"><i id="prog"></i></div><span class="small" id="cnt">0/40</span><button class="btn sm" type="button" id="submit">Submit</button></div></div>
<div class="wrap" id="test" hidden style="padding-bottom:40px">
<div class="dots" id="pal" aria-label="Question palette"></div>
<div id="res" class="note mint" hidden aria-live="polite"></div>
<div class="qcard" id="q"></div>
</div>
""", f"""<script>{{
const M={json.dumps(MOCK, ensure_ascii=False)},Q=M.questions,L="abcd",ch=Q.map(()=>null);
let i=0,left=3600,tick=null,timed=true,done=false;
const e=s=>s.replace(/[&<>"']/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]));
const $=id=>document.getElementById(id),fmt=s=>String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");
function caseHTML(t){{let o="",ul=0;t.split("\\n").forEach(l=>{{if(l.startsWith("- ")){{if(!ul){{o+="<ul>";ul=1}}o+="<li>"+e(l.slice(2))+"</li>"}}else{{if(ul){{o+="</ul>";ul=0}}if(l.trim())o+="<p>"+e(l)+"</p>"}}}});return o+(ul?"</ul>":"")}}
function pal(){{$("pal").innerHTML=Q.map((q,k)=>{{let c=k===i?"cur ":"";if(done)c+=ch[k]===null?"":ch[k]===q.answer?"ok":"bad";else if(ch[k]!==null)c+="ans";return "<button type='button' class='"+c+"' data-k='"+k+"' aria-label='"+q.id+"'>"+q.id+"</button>"}}).join("");
 $("pal").querySelectorAll("button").forEach(b=>b.onclick=()=>{{i=+b.dataset.k;draw()}});
 const n=ch.filter(x=>x!==null).length;$("cnt").textContent=n+"/"+Q.length;$("prog").style.width=n/Q.length*100+"%"}}
function draw(){{
 const q=Q[i],k=ch[i],m=q.section==="A"?1:2;
 let h="<p class='small muted'>"+(q.section==="A"?"Section A":"Section B · "+e(q.case))+" · "+m+" mark"+(m>1?"s":"")+"</p>";
 if(q.case)h+="<div class='case'>"+caseHTML(M.cases[q.case])+"</div>";
 h+="<h2>"+q.id+". "+e(q.prompt)+"</h2>"+q.options.map((o,j)=>{{let c="opt";if(done){{if(j===q.answer)c+=" right";else if(j===k)c+=" wrong"}}return "<button type='button' class='"+c+"' data-j='"+j+"' aria-pressed='"+(k===j)+"'"+(done?" disabled":"")+"><b>"+L[j]+"</b><span>"+e(o)+"</span></button>"}}).join("");
 if(done)h+="<div class='fb'><strong>"+(k===null?"Skipped (0).":k===q.answer?"Correct (+"+m+").":"Wrong (−"+m/4+").")+"</strong> Answer: "+L[q.answer]+". "+e(q.why)+"</div>";
 h+="<div class='qnav'><button class='btn ghost' type='button' id='pv'"+(i===0?" disabled":"")+">Previous</button>"+(!done&&k!==null?"<button class='btn sm ghost' type='button' id='cl'>Clear answer</button>":"")+"<button class='btn' type='button' id='nx'"+(i===Q.length-1?" disabled":"")+">Next</button></div>";
 $("q").innerHTML=h;
 $("q").querySelectorAll(".opt").forEach(b=>b.onclick=()=>{{ch[i]=+b.dataset.j;draw()}});
 $("pv").onclick=()=>{{i--;draw()}};$("nx").onclick=()=>{{i++;draw()}};if($("cl"))$("cl").onclick=()=>{{ch[i]=null;draw()}};
 pal();
}}
function start(t){{timed=t;$("intro").hidden=true;$("tb").hidden=false;$("test").hidden=false;draw();
 if(!t){{$("timer").textContent="Practice";return}}tick=setInterval(()=>{{left--;$("timer").textContent=fmt(left);if(left<=0)submit(true)}},1000)}}
function submit(auto){{
 if(done)return;const un=ch.filter(x=>x===null).length,sb=$("submit");
 if(!auto&&un>0&&sb.dataset.armed!=="1"){{sb.dataset.armed="1";sb.textContent="Submit with "+un+" unanswered?";setTimeout(()=>{{sb.dataset.armed="";sb.textContent="Submit"}},4000);return}}
 done=true;clearInterval(tick);sb.hidden=true;
 let s=0,a=0,b=0,c=0,w=0;Q.forEach((q,k)=>{{const m=q.section==="A"?1:2,p=ch[k]===null?0:ch[k]===q.answer?m:-m/4;s+=p;if(q.section==="A")a+=p;else b+=p;if(ch[k]===q.answer)c++;else if(ch[k]!==null)w++}});
 const r=$("res");r.hidden=false;r.innerHTML="<strong>"+s.toFixed(2)+" / 50 · "+(s>=30?"Pass":"Not yet")+"</strong>Section A "+a.toFixed(2)+"/30 · Section B "+b.toFixed(2)+"/20 · "+c+" correct, "+w+" wrong, "+(Q.length-c-w)+" skipped"+(timed?" · time used "+fmt(3600-Math.max(left,0)):"")+". Green and red numbers in the palette show where to review. <button class='btn sm ghost' type='button' onclick='location.reload()' style='margin-left:8px'>Retake</button>";
 i=0;draw();window.scrollTo({{top:0,behavior:"smooth"}});
}}
$("go").onclick=()=>start(true);$("practice").onclick=()=>start(false);$("submit").onclick=()=>submit(false);
}}</script>""")

# ================= STAY UPDATED =================
feeds = [("SEBI RSS feed",S["rss"],"Press releases, circulars and orders as they're published","Daily skim"),
 ("SEBI website: Legal → Circulars","https://www.sebi.gov.in/","Filter for \"investment adviser\", \"research analyst\", \"intermediaries\"","Weekly"),
 ("BSE IA/RA portal",S["bseportal"],"Supervisory notices, fees, audit and filing deadlines","Monthly once registered"),
 ("NISM certifications",S["nismcerts"],"Syllabus revisions, fees, workbook editions","Before booking"),
 ("AMFI","https://www.amfiindia.com/","Returns data you cite; distributor updates","Monthly"),
 ("ASCI","https://www.ascionline.in/","Influencer ad guidelines and complaint decisions","Quarterly")]
tl = [("7 Apr 2027","Common Advertisement Code takes effect",S["cac"],True),
 ("9 Nov 2026","RA amendment: call-recording relief for institutional clients",S["ra26"],False),
 ("23 Oct 2026","Avadhut Sathe final order: ₹546.17 cr refund, ₹11.5 cr penalties",S["sathe"],False),
 ("8 Oct 2026","Common Advertisement Code notified",S["cac"],False),
 ("3 Aug 2026","PaRRVA enrolment deadline for performance claims",S["parrva"],False),
 ("1 Jul 2026","30-day price lag replaces three months for educators",S["may26"],False),
 ("1 May 2026","Registered name and number required on social media",S["smp"],False),
 ("1 Apr 2026","SEBI (Mutual Funds) Regulations, 2026 in force",S["mf26"],False),
 ("25 Mar 2026","SEBI–Google partnership on finfluencers",S["g26"],False),
 ("6 Feb 2026","New IA and RA master circulars",S["iamc"],False),
 ("25 Nov 2025","Qualification overhaul: graduate or CFA + NISM",S["ia25"],False),
 ("Oct 2025","IAs may give second opinions on existing distribution assets",S["second"],False),
 ("31 Jul 2025","Meta requires SEBI verification for investment ads",S["meta"],False),
 ("2 Apr 2025","Advance fees allowed for up to one year",S["adv"],False),
 ("29 Jan 2025","FAQs define \"engaged solely in education\"",S["jan25"],False),
 ("16 Dec 2024","IA/RA overhaul: deposit, part-time category, IA+RA allowed",S["dec24"],False),
 ("22 Oct 2024","Association rules circular",S["oct24"],False),
 ("29 Aug 2024","Intermediaries Reg 16A in force",S["oct24"],False)]
P["stay-updated.html"] = ("Stay updated","A 20-minute weekly routine, official feeds and a timeline of SEBI rule changes for finance creators and advisers.", f"""
<div class="wrap hero"><span class="kicker">Staying current</span><h1>20 minutes a week</h1>
<p class="lede">These rules changed at least eight times between Dec 2024 and Oct 2026. Follow official sources, and check summaries against the original.</p>
<p><a class="btn" href="{S['rss']}" target="_blank" rel="noopener">Subscribe to SEBI's RSS feed</a></p></div>
{subnav([("#routine","Routine"),("#feeds","Where to watch"),("#timeline","Rule timeline")])}
{block("routine","Routine","A suggested routine. "+G(),'''<div class="cards">
<article class="pc"><h3>Daily · 2 min</h3><p>Skim SEBI's RSS feed for "adviser", "research analyst", "intermediar", "influencer", "advertisement", "mutual fund".</p></article>
<article class="pc"><h3>Weekly · 15 min</h3><p>Open matching circulars and consultation papers. Note effective dates. Update your phrase bank or checklist if needed.</p></article>
<article class="pc"><h3>Monthly · 30 min</h3><p>Read one recent SEBI order on unregistered advice and note what content SEBI relied on.</p></article>
<article class="pc"><h3>Quarterly · 2 hrs</h3><p>Audit your top 20 videos against the checklist. Re-check ASCI and platform ad policies.</p></article>
</div>''')}
{block("feeds","Where to watch","",table(["Source","What you get","How often"],[(a(u,f"<strong>{n}</strong>"),d,o) for n,u,d,o in feeds]))}
{block("timeline","Rule-change timeline","Newest first.",'<ol class="vt">'+"".join(f'<li class="{"up" if up else ""}"><time>{d}</time>{a(u,t)}</li>' for d,t,u,up in tl)+"</ol>")}
""")

# ================= SOURCES =================
groups = [("Regulations and circulars",[("SEBI (Investment Advisers) Regulations, 2013, consolidated",S["iaregs"]),("IA (Second Amendment) Regulations, 2025",S["ia25"]),("SEBI (Research Analysts) Regulations, 2014, consolidated",S["raregs"]),("Association rules circular, 22 Oct 2024",S["oct24"]),("Education FAQs, 29 Jan 2025",S["jan25"]),("Social-media disclosure circular, 26 Feb 2026",S["smp"]),("PaRRVA circular, 3 Aug 2026",S["parrva"]),("IA second-opinion circular, Oct 2025",S["second"]),("SEBI (Mutual Funds) Regulations, 2026",S["mf26"]),("SEBI IA FAQ, Aug 2025",S["iafaq"])]),
 ("Applying and exams",[("NISM: how to become a SEBI-registered IA",S["nismguide"]),("NISM certification portal",S["nismportal"]),("BSE IA/RA portal",S["bseportal"]),("NISM certifications and fees",S["nismcerts"]),("NISM X-A",S["nismxa"]),("NISM X-B",S["nismxb"]),("NISM X-C",S["nismxc"]),("NISM XV",S["nismxv"]),("BASL membership fee schedule (2021)",S["basl"]),("AMFI ARN fees",S["amfi"])]),
 ("Enforcement and platforms",[("Avadhut Sathe final order (LiveLaw)",S["sathe"]),("1.33 lakh items escalated (TaxGuru)",S["t133"]),("1.2 lakh posts removed (Tribune/ANI)",S["t120"]),("70,000 removed by Mar 2025 (Business Standard)",S["t70"]),("Meta ad verification (Storyboard18)",S["meta"]),("Google/YouTube verification (MediaNama)",S["gads"]),("SEBI–Google partnership (Mondaq)",S["g26"]),("ASCI 2023 rules (Outlook Business)",S["asci23"]),("ASCI 2025 refinement (Campaign India)",S["asci25"]),("CFA Institute 2026 study (summary)",S["cfa26"])]),
 ("Secondary summaries: check against the original",[("30-day lag, May 2026 (TaxGuru)",S["may26"]),("IA master circular, Feb 2026 (Taxmann)",S["iamc"]),("RA master circular, Feb 2026 (TaxGuru)",S["ramc"]),("Advance fees, Apr 2025 (TaxGuru)",S["adv"]),("Common Advertisement Code (Fox Mandal)",S["cac"]),("Dec 2024 amendments (The Week/PTI)",S["dec24"]),("RA 2026 amendment (CorpLaw Updates)",S["ra26"])])]
P["sources.html"] = ("Sources","Regulations, circulars, portals and reports used on this site, plus questions to take to a lawyer.", f"""
<div class="wrap hero"><h1>Sources</h1><p class="lede">Primary SEBI, NISM and BSE documents where possible. Secondary summaries are grouped separately.</p></div>
{"".join(block(f"g{k}",g,"",'<div class="cards">'+"".join(f'<article class="pc"><h3 style="font-weight:500;font-family:var(--body);font-size:.95rem">{a(u,t)}</h3></article>' for t,u in items)+"</div>") for k,(g,items) in enumerate(groups))}
{block("lawyer","Questions for a lawyer","",'''<ol class="steps">
<li><div><p>Do YouTube ad revenue, memberships or sponsorships count as "consideration" under IA Reg 2(1)(m)?</p></div></li>
<li><div><p>Does the IA "widely available public media" proviso cover fund opinions in videos? Do RA rules reach comments on stocks inside fund portfolios?</p></div></li>
<li><div><p>Is backward-looking critique ("bought too late") a "recommendation" under the Reg 16A rules?</p></div></li>
<li><div><p>Does a monetised channel make you a part-time IA, capped at 75 clients?</p></div></li>
<li><div><p>Which revenue lines may an IA keep: YouTube ads, non-financial brand deals, paid courses?</p></div></li>
<li><div><p>How will the Common Advertisement Code treat a video with a "book a consultation" link?</p></div></li>
</ol>''')}
""")

# write
for fn,(title,desc,body,*js) in P.items():
    open(os.path.join(OUT,fn),"w",encoding="utf-8").write(page(fn,title,desc,body,js[0] if js else ""))
def redirect(to): return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{to}"></head><body><p>This page moved to <a href="{to}">{to}</a>.</p></body></html>'
open(os.path.join(OUT,"registration.html"),"w").write(redirect("get-registered.html"))
open(os.path.join(OUT,"study-plan.html"),"w").write(redirect("learn.html"))
open(os.path.join(OUT,"404.html"),"w",encoding="utf-8").write(page("404.html","Not found","Not found",'<div class="wrap hero"><h1>Page not found</h1><p><a class="btn" href="index.html">Go to the home page</a></p></div>'))
open(os.path.join(OUT,".nojekyll"),"w").write("")
print("built", len(P), "pages")
