"""Builds the static GitHub Pages site into docs/ from content below + JSON data."""
import json, html, re, sys, os

OUT = sys.argv[1]
MOCK = json.load(open(sys.argv[2], encoding="utf-8"))
QUIZ = json.load(open(sys.argv[3], encoding="utf-8"))
ASOF = "14 Dec 2026"

def C(): return '<span class="tag t-certain" title="Read in the regulation, circular or official source">Certain</span>'
def L(): return '<span class="tag t-likely" title="Strong inference from the text or a reliable secondary source">Likely</span>'
def G(): return '<span class="tag t-guess" title="Filling a gap: verify before relying on it">Guessing</span>'

NAV = [("index.html","Home"),("what-to-say.html","What to say"),("channel-safety.html","Channel safety"),
       ("registration.html","Registration"),("study-plan.html","Study plan"),("mock-test.html","Mock test"),
       ("quiz.html","Quiz"),("stay-updated.html","Stay updated"),("sources.html","Sources")]

def page(fname, title, body, desc, extra_js=""):
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{cur if h==fname else ""}>{t}</a>' for h,t in NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · Fund-review creator's SEBI handbook</title>
<meta name="claude:search" content="A plain-English handbook website for Indian mutual fund review creators on staying within SEBI rules. Readers browse a phrase bank of what to say with and without registration, content risk tiers, an IA vs RA vs MFD comparison, a 12-week exam study plan, a timed mock test, a quiz and an update routine. Calm off-white reference-manual look with a teal accent; also called a compliance guide or finfluencer rulebook.">
<meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="assets/style.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='7' fill='%231f5f5b'/><path d='M9 17l5 5 9-11' stroke='white' stroke-width='3.5' fill='none' stroke-linecap='round' stroke-linejoin='round'/></svg>">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="site"><div class="bar">
<a class="brand" href="index.html">Fund-review creator's SEBI handbook<small>Stay on the right side of the rules · as of {ASOF}</small></a>
<nav class="main" aria-label="Main">{nav}</nav>
</div></header>
<main id="content">
{body}
</main>
<footer class="site"><div class="bar">
<p>Research, not legal advice. Rules as of {ASOF}. Confidence tags: {C()} read in the rule or official source · {L()} strong inference · {G()} estimate, verify it. Confirm anything you act on with a securities lawyer or compliance professional.</p>
</div></footer>
<script>
document.querySelectorAll("button.copy").forEach(b=>b.addEventListener("click",()=>{{const t=b.parentElement.querySelector("code").innerText;navigator.clipboard&&navigator.clipboard.writeText(t).then(()=>{{b.textContent="Copied";setTimeout(()=>b.textContent="Copy",1500)}})}}));
</script>
{extra_js}
</body>
</html>
"""

def table(headers, rows):
    th = "".join(f"<th scope=\"col\">{h}</th>" for h in headers)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'

def tpl(text):
    return f'<pre class="template"><button class="copy" type="button">Copy</button><code>{html.escape(text)}</code></pre>'

def a(url, text): return f'<a href="{url}" rel="noopener">{text}</a>'

S = {  # sources used across pages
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
 "basl": "https://taxguru.in/?p=907561",
 "nismxa": "https://www.nism.ac.in/revamp-nism/investment-adviser-level-1/",
 "nismxa_ann": "https://nism.ac.in/wp-content/uploads/2024/12/NISM-Series-X-A-Investment-Adviser-Level-1-Annexure-1.pdf",
 "nismxa_faq": "https://www.nism.ac.in/frequently-asked-questions-investment-adviser-level-1",
 "nismxb": "https://www.nism.ac.in/revamp-nism/investment-advisors-level-2/",
 "nismxc": "https://www.nism.ac.in/revamp-nism/frequently-asked-questions-investment-adviser-certification-renewal-examination/",
 "nismxv": "https://www.nism.ac.in/revamp-nism/research-analyst-certification-examination/",
 "nismxv_faq": "https://www.nism.ac.in/revamp-nism/frequently-asked-questions-research-analyst/",
 "nismva": "https://nism.ac.in/mutual-fund-distributors",
 "nismcerts": "https://nism.ac.in/nism-certifications-2",
 "amfi": "https://amfiindia.com/revised-arn-euin-registration",
 "rss": "https://www.sebi.gov.in/rss.html",
 "takedown133": "https://taxguru.in/sebi/sebi-flags-1-33-lakh-misleading-posts-due-finfluencer-misuse-social-media.html",
 "takedown120": "https://www.tribuneindia.com/news/ai-tools/sebi-removes-1-2-lakh-misleading-finfluencer-posts-deploys-ai-sudarshan-chairman",
 "takedown70": "https://www.business-standard.com/amp/markets/news/unregistered-advisors-a-threat-70k-misleading-posts-removed-narayan-125032100779_1.html",
 "meta": "https://www.storyboard18.com/social-media/meta-cracks-down-on-finfluencer-fraud-with-mandatory-sebi-verification-for-investment-ads-72424.htm",
 "googleads": "https://www.medianama.com/2025/07/223-meta-sebi-verification-indian-investment-ads/",
 "google26": "https://www.mondaq.com/india/financial-services/1769464/safeguarding-indias-retail-investors-in-the-age-of-finfluencers",
 "asci23": "https://business.outlookindia.com/news/finfluencers-must-disclose-sebi-registration-number-qualifications-on-social-media-and-other-platforms-asci-news-311624",
 "asci25": "https://www.campaignindia.in/article/influencers-credentials-please-asci-draws-the-line-on-advice/502204",
 "cfa26": "https://www.someshrenganathan.com/2026/12/Research-Analysts-and-Finfluencers.html",
}

pages = {}

# ---------------- HOME ----------------
pages["index.html"] = ("Home", "Plain-English guide for Indian mutual fund review creators: what you can say, how to keep channels safe, and how to become a SEBI-registered Investment Adviser.", f"""
<section class="hero">
<p class="eyebrow">For creators who review Indian mutual funds</p>
<h1>Talk about funds without getting on the wrong side of SEBI.</h1>
<p class="lede">What you can publish today, what changes once you register, how platforms take content down, and a study plan to pass the exams for Investment Adviser registration.</p>
<p class="asof">Rules as of {ASOF}. Research, not legal advice.</p>
</section>

<div class="callout"><strong>The part most creators get wrong</strong>
Calling a video "education" or adding "not investment advice" does not protect it. SEBI judges what the content actually does. {C()} If it tells viewers to buy, sell, hold, switch or exit a named fund or stock, it is advice, whatever the label says. In its 23 Oct 2026 final order against Avadhut Sathe Trading Academy, SEBI treated "education" courses as unregistered advice. It ordered a ₹546.17 crore refund and ₹11.5 crore in penalties. ({a(S["sathe"],"report")})</div>

<h2>The rules in four lines</h2>
<ol class="steps">
<li><strong>Describe, don't direct.</strong> Reporting what a fund disclosed (buys, sells, cash, gold, silver, REIT weights, sourced returns) is defensible. Telling viewers what to do about it needs registration. {L()}</li>
<li><strong>Mind the 30-day price window.</strong> Since 1 Jul 2026, an unregistered "educator" must not name a security alongside market prices from the last 30 days in a way that implies a view. It used to be three months. {C()}</li>
<li><strong>No return claims, ever.</strong> "My picks beat Fund X" is one of the two prohibited activities, along with advice. {C()}</li>
<li><strong>Registration unlocks opinions.</strong> An individual Investment Adviser (IA) can give views on funds in public, with disclosures. The requirements are a graduate degree, NISM X-A and X-B, and a ₹1 lakh deposit. {C()}</li>
</ol>

<h2>Start here</h2>
<div class="cards">
<a class="card" href="what-to-say.html"><h3>What to say</h3><p>Phrase bank for unregistered and registered creators, a safe script structure for monthly reviews, and disclaimer templates.</p></a>
<a class="card" href="channel-safety.html"><h3>Channel safety</h3><p>How takedowns happen, platform ad rules, and green, amber and red content tiers for YouTube, Instagram, X, Threads and LinkedIn.</p></a>
<a class="card" href="registration.html"><h3>Registration</h3><p>IA, RA and MFD compared side by side, what can be combined, and a roadmap from zero with costs.</p></a>
<a class="card" href="study-plan.html"><h3>Study plan</h3><p>Exam formats, a reading list in priority order and a 12-week plan to pass NISM X-A and X-B.</p></a>
<a class="card" href="mock-test.html"><h3>Mock test</h3><p>Timed 50-mark paper with negative marking and a full answer review.</p></a>
<a class="card" href="quiz.html"><h3>Quick quiz</h3><p>15 questions with hints and explanations. About 10 minutes.</p></a>
<a class="card" href="stay-updated.html"><h3>Stay updated</h3><p>Official feeds, a weekly, monthly and quarterly routine, and a timeline of rule changes.</p></a>
<a class="card" href="sources.html"><h3>Sources</h3><p>Every regulation, circular and report this site relies on.</p></a>
</div>

<h2>Which registration fits a fund-review channel?</h2>
<p class="prose">Individual Investment Adviser. {L()} It is the one registration that clearly covers opinions on mutual fund schemes and paid advice later. A Research Analyst licence covers only securities listed on an exchange, which leaves open-ended fund units out. A distributor (MFD) earns AMC commissions. That conflicts with independent reviews, and an individual IA cannot also distribute. {C()} <a href="registration.html">See the full comparison</a>.</p>
""")

# ---------------- WHAT TO SAY ----------------
phrase_rows = [
 ["Portfolio changes",
  "<span class='ok'>Say:</span> \"In its October disclosure, the fund cut Infosys from 8% to 3%.\"",
  "<span class='no'>Avoid:</span> \"They're dumping IT, so should you.\"",
  "Can add a view: \"We think this raises the fund's risk, so investors should review their allocation.\" Show your registration number and any holdings you have in it."],
 ["Returns and comparisons",
  "<span class='ok'>Say:</span> \"Over 1, 3 and 5 years: x%, y% and z% against the benchmark (AMFI, as of date).\"",
  "<span class='no'>Avoid:</span> \"Best fund of 2027\", \"top 5 to buy\", star ratings, rankings.",
  "Can compare and rank with reasoning, but no superlatives or assurances in ads (Common Advertisement Code, from 7 Apr 2027)."],
 ["Fund manager decisions",
  "<span class='grey'>Grey zone:</span> \"With hindsight, the exit came after a 20% fall. Here's what was public at the time.\"",
  "<span class='no'>Avoid:</span> \"They bought too late, so exit the fund\", or any verdict shown next to price charts from the last 30 days.",
  "Allowed as research or opinion, with disclosures."],
 ["Buy / sell / hold / switch",
  "<span class='no'>Never</span> about a named fund or stock.",
  "<span class='no'>Avoid:</span> \"Start a SIP in\", \"add on dips\", \"trim\", \"move to Fund Y\".",
  "Allowed, ideally in general terms (\"for long-horizon investors…\"). Personalised advice only to clients under an agreement with risk profiling."],
 ["Stock commentary inside portfolios",
  "<span class='ok'>Say:</span> what the stock is and why funds might hold it, using price data more than 30 days old.",
  "<span class='no'>Avoid:</span> target prices, \"will rally\", or recent charts that imply a view.",
  "Research on listed stocks is covered by the IA exemption from RA registration, provided you follow RA Chapter III disclosures."],
 ["Viewer questions in comments or DMs",
  "<span class='ok'>Say:</span> \"I can't comment on your holdings. Please speak to a SEBI-registered investment adviser.\"",
  "<span class='no'>Avoid:</span> \"Hold it\", \"exit\", \"that's a good fund for you\".",
  "Only after onboarding: agreement, KYC, risk profiling and a fee within caps. A \"book a call\" link makes the post an ad under the Common Advertisement Code."],
 ["Your own track record",
  "<span class='no'>Never.</span> No \"my portfolio returned 40%\", screenshots of P&amp;L or \"my picks beat\".",
  "Return or performance claims are prohibited activity (ii).",
  "Only past performance certified through PaRRVA (enrolment required by 3 Aug 2026)."],
 ["What you call yourself",
  "<span class='ok'>Say:</span> \"creator\", \"educator\", \"I review fund disclosures\".",
  "<span class='no'>Avoid:</span> \"adviser\", \"advisory\", \"wealth manager\", \"IFA\", \"analyst\", or any hint of SEBI approval.",
  "\"SEBI Registered Investment Adviser\" with your registration number on every handle and at the start of every post."],
 ["Sponsorships and affiliate links",
  "<span class='ok'>OK:</span> non-financial brands, disclosed as an ad under ASCI rules.",
  "<span class='no'>Avoid:</span> AMC, broker, MFD or investment-app money or referral links while your content contains any advice or claims. They are barred from associating with you.",
  "No payments from product makers. An IA's only income is client fees."],
 ["Paid memberships and courses",
  "<span class='grey'>Grey zone:</span> pure concept teaching is fine.",
  "<span class='no'>Avoid:</span> any fund or stock views inside paid products. This was the core of the Sathe and Asmita Patel cases.",
  "Fee caps apply to advice: ₹1.51 lakh per family per year or 2.5% of AUA, with advance fees for up to one year."],
 ["Ads and boosted posts",
  "<span class='no'>Not available</span> for securities or investment content without SEBI registration on Meta, Google or YouTube.",
  "Boosting a fund-review reel is an investment ad.",
  "Allowed after platform verification of your SEBI registration."],
]

script_unreg = """[0:00] Disclaimer card (on screen, 5+ seconds, also spoken):
"I'm not SEBI-registered. This video describes publicly disclosed portfolio data.
It is not investment advice or a recommendation. Talk to a SEBI-registered
investment adviser before acting."

[0:10] Source and date
"Data: <AMC> monthly portfolio disclosure for <month>, published <date>.
Returns: AMFI, as of <date>. Links in the description."

[0:30] What changed (facts only)
- New positions, exits, biggest increases and cuts, by weight
- Cash, debt, gold/silver ETF and REIT/InvIT allocation, then vs now
- No live or <30-day-old price charts next to named stocks

[4:00] Context (public sources only)
- What the AMC's own factsheet or commentary says about the change
- How it fits the scheme's stated mandate and category rules

[7:00] Questions an investor could ask (not answers)
- "Does this change fit why you hold the fund?"
- "Is the fund still true to its category?"

[9:00] Recap without a verdict, then repeat the disclaimer.
No "buy / exit / switch", no ranking, no claims about your own returns."""

script_reg = """[0:00] Registration card (required since 1 May 2026):
"<Registered name>, SEBI Registered Investment Adviser, Reg. No. INA__________"

[0:05] Disclosures
"Registration granted by SEBI and certification from NISM in no way
guarantee performance of the intermediary or provide any assurance
of returns to investors. Investment in securities market are subject
to market risks. Read all the related documents carefully before investing."
+ "I / my family hold <fund/stock> : Yes/No"

[0:30] Facts, as in the unregistered version

[5:00] Our view (allowed now), in general terms:
"For long-horizon equity investors, we think this change ... ;
we'd review the fund at the next rebalance."

[9:00] Call to action, if any = an advertisement (Common Advertisement
Code, from 7 Apr 2027): no testimonials, no return promises,
past performance only via PaRRVA, report within 3 working days."""

disc_unreg = """Not SEBI registered. This content explains publicly disclosed mutual fund portfolio data for education only. It is not investment advice, a recommendation, or an offer to buy or sell any security or fund. Past performance does not indicate future returns. Data sources and dates are in the description. Please consult a SEBI-registered investment adviser before investing. I do / do not hold the funds discussed."""
disc_reg = """<Registered name> | SEBI Registered Investment Adviser | Reg. No. INA__________ | BASL Membership No. _____
Registration granted by SEBI, membership of BASL and certification from NISM in no way guarantee performance of the intermediary or provide any assurance of returns to investors. Investment in securities market are subject to market risks. Read all the related documents carefully before investing.
Disclosure: I / my family hold [ ] the securities discussed. No compensation received from any AMC, broker or issuer mentioned."""

checklist = [
 "Every number has a source and an as-of date (AMC disclosure, factsheet, AMFI)",
 "No buy, sell, hold, switch, exit, \"start a SIP\" or \"add on dips\" about a named fund or stock",
 "No ranking or \"best / top / must-have\" language",
 "No price chart or price move from the last 30 days shown next to a named security with any view attached",
 "No claim about my own returns, picks or portfolio",
 "Disclaimer at the start (spoken and on screen), in the description, and in the bio",
 "Own holdings in discussed funds or stocks disclosed",
 "No AMC, broker, MFD or investing-app sponsorship, affiliate or referral link",
 "Thumbnail and title don't imply a recommendation (\"SELL NOW?!\", \"This fund will 2x\")",
 "Pinned comment repeats the disclaimer; replies to \"should I buy?\" use the stock response",
 "Script, sources and final cut saved in the episode folder",
]
pages["what-to-say.html"] = ("What to say", "Phrase bank, script templates and disclaimers for fund-review videos, with and without SEBI registration.", f"""
<section class="hero">
<p class="eyebrow">Scripts, phrases, disclaimers</p>
<h1>What you can say, with and without registration</h1>
<p class="lede">The test is what the content does, not what it calls itself. Unregistered, you may describe and explain. Registered as an IA, you may also give a view, with disclosures.</p>
</section>

<h2>Phrase bank</h2>
<p class="prose">The "Registered IA" column assumes individual IA registration with the social-media disclosures in place. {L()} for the grey-zone rows. The "never" rows rest on the two prohibited activities in the {a(S["oct24"],"22 Oct 2024 circular")}. {C()}</p>
{table(["Topic","Unregistered: safer","Unregistered: avoid","Registered IA"], phrase_rows)}

<h2>The 30-day price rule, precisely</h2>
<div class="callout info"><strong>FAQ Q8, as amended by SEBI on 8 May 2026 (in force 1 Jul 2026)</strong>
A person engaged solely in education should not use market price data of the preceding <em>30 days</em> to speak about or display the name of any security, including code names, in a way that indicates its future price, advice or a recommendation. The earlier limit was three months. {C()} ({a(S["may26"],"summary")}, {a(S["jan25"],"original FAQs")})</div>
<p class="prose">In practice, for a monthly review published around the 10th–20th: show holdings and weights, not recent price charts. If you need a price, use one more than 30 days old and attach no view to it. The lag does not rescue a recommendation. "Exit this fund" is advice whatever the dates. {L()}</p>

<h2>Script structure for a monthly review</h2>
<h3>Unregistered version</h3>
{tpl(script_unreg)}
<h3>After IA registration</h3>
{tpl(script_reg)}
<p class="prose asof">The registered disclaimer follows the wording SEBI requires IAs to use. Check the current master circular for the exact text before you publish. {L()}</p>

<h2>Disclaimer templates</h2>
<h3>Unregistered: description, bio and pinned comment</h3>
{tpl(disc_unreg)}
<p class="prose">A disclaimer is necessary but not enough. It does not turn a recommendation into education, it does not reopen sponsorships, and it does not protect misleading data. {L()}</p>
<h3>Registered IA: every handle and every post</h3>
{tpl(disc_reg)}
<p class="prose">Since 1 May 2026, the registered name and number must appear on each handle's home page near the handle name and at the start of every securities-related post. ({a(S["smp"],"circular, 26 Feb 2026")}) {C()}</p>

<h2>Stock reply for "Should I buy / hold / exit?"</h2>
{tpl("Thanks for asking! I can't comment on anyone's personal holdings. I'm not a SEBI-registered investment adviser, and this channel only explains publicly disclosed data. A SEBI-registered investment adviser can look at your full situation. You can check registration on SEBI's website.")}

<h2>Pre-publish checklist</h2>
<p class="prose">Run this for every video, reel, thread and post. Boxes reset when you reload.</p>
<ul class="check">{"".join(f'<li><label><input type="checkbox"> <span>{html.escape(x)}</span></label></li>' for x in checklist)}</ul>

<h2>Platform-specific notes</h2>
{table(["Platform","Where risk hides","Do this"],[
 ["YouTube","Titles and thumbnails (\"EXIT NOW?\"), live-stream chat, community posts, Shorts without context","Disclaimer in the first 10 seconds and the description; pin it; moderate live chat; no recommendation-style thumbnails"],
 ["Instagram","Reels captions, Stories polls (\"Buy or sell?\"), DMs, Broadcast channels, boosted posts","Disclaimer in caption and bio; no polls on named funds; DM stock reply; don't boost securities content"],
 ["X / Threads","Short replies that read as calls (\"exit\"), quote-posts of price charts","Reply with facts plus a source; no one-word verdicts; no recent charts with names"],
 ["LinkedIn","Posts pitching future advisory services before registration","No \"DM me for portfolio review\" until registered; keep it educational"],
 ["Telegram / WhatsApp","Communities are where SEBI has found most \"tips\" activity","Avoid running fund or stock discussion groups until registered"],
])}
<p class="prose asof">The platform notes are practical guidance drawn from the rules above and SEBI's enforcement pattern. {L()}</p>
""")

# ---------------- CHANNEL SAFETY ----------------
pages["channel-safety.html"] = ("Channel safety", "How SEBI and platforms take down finfluencer content in India, and how to keep YouTube and Instagram channels on the right side.", f"""
<section class="hero">
<p class="eyebrow">Keeping channels up</p>
<h1>How takedowns happen, and how to stay clear of them</h1>
<p class="lede">You can't opt out of SEBI's rules, but you can stay well inside them. Takedowns target content that advises, recommends or claims returns without registration, or that misleads.</p>
</section>

<h2>How enforcement works today</h2>
{table(["Route","What happens","Scale / date","Confidence"],[
 ["SEBI escalation to platforms","SEBI flags misleading or manipulative securities content; platforms remove it","1,33,000+ items escalated for removal by 28 Feb 2026 ("+a(S["takedown133"],"govt reply")+"); SEBI's chairman cited 1.2 lakh+ removed in Mar 2026 ("+a(S["takedown120"],"ANI")+"); 70,000 by Mar 2025 ("+a(S["takedown70"],"PTI")+")",C()],
 ["SEBI enforcement orders","Investigation, interim and final orders: bans, refunds, impounding, penalties","Avadhut Sathe final order, 23 Oct 2026: ₹546.17 cr refund + ₹11.5 cr penalties ("+a(S["sathe"],"report")+")",C()],
 ["Platform ad verification","Securities or investment ads need verified SEBI registration","Meta: from 31 Jul 2025 ("+a(S["meta"],"report")+"); Google/YouTube: India financial-services verification ("+a(S["googleads"],"report")+")",C()],
 ["SEBI–Google partnership","Tracking unregistered finfluencer networks; API-based ad verification","Announced 25 Mar 2026 ("+a(S["google26"],"summary")+")",L()],
 ["ASCI (ad self-regulator)","Paid finance promotions with technical advice need SEBI registration and its disclosure","2023 guidelines, refined Apr 2025 ("+a(S["asci25"],"report")+")",C()],
 ["Monitoring tools","SEBI's chairman described an AI tool (\"Sudarshan\") tracking content; a government reply said AI surveillance was not deployed","Sources conflict, Mar 2026",G()],
])}

<h2>Content tiers</h2>
<div class="tiers">
<div class="tier green"><h3>Green: publish</h3><ul>
<li>Sourced portfolio changes, weights, cash, gold, silver and REIT allocation</li>
<li>Returns versus benchmark from AMFI or factsheets, with dates</li>
<li>Concepts: expense ratios, categories, rolling returns, risk-o-meter</li>
<li>Regulation news, how to read a factsheet</li>
<li>Prices more than 30 days old, with no view attached</li></ul></div>
<div class="tier amber"><h3>Amber: rework first</h3><ul>
<li>Hindsight critique of manager timing</li>
<li>"Why might the manager have done this?" analysis</li>
<li>Comparing funds side by side without ranking</li>
<li>Paid courses on concepts</li>
<li>Collaborations with any finance brand</li></ul></div>
<div class="tier red"><h3>Red: don't publish unregistered</h3><ul>
<li>Buy, sell, hold, switch or exit on a named fund or stock</li>
<li>"Top funds for 2027", model portfolios, ratings</li>
<li>Your own returns or picks' performance</li>
<li>Recent price charts with a view on the stock</li>
<li>AMC, broker or MFD sponsorships or referral links</li>
<li>Boosted or paid ads for investment content</li></ul></div>
</div>
<p class="prose asof">The tiers apply the rules to typical content. Red items rest on the prohibited activities and platform ad rules {C()}. Amber items are judgment calls {L()}.</p>

<h2>If content is flagged or a notice arrives</h2>
<ol class="steps">
<li><strong>Don't delete in a panic.</strong> Download the video, script and sources first. Deleting can look like concealment if SEBI later asks. {L()}</li>
<li><strong>Read what's alleged.</strong> A platform policy strike, an ASCI complaint and a SEBI notice are different processes with different deadlines. {L()}</li>
<li><strong>Call a securities lawyer before replying to SEBI.</strong> Replies to show-cause notices become part of the record. {L()}</li>
<li><strong>Fix the pattern, not just the post.</strong> Re-run the checklist across your back catalogue, starting with the most-viewed videos. {L()}</li>
<li><strong>Appeal platform actions with your sources.</strong> Show the factual, sourced nature of the content and the disclaimer placement. {G()}</li>
</ol>

<h2>Resilience habits</h2>
<ul class="prose">
<li>Keep an episode folder with the script, data files, source links and final export. It's your evidence that content was factual.</li>
<li>Run a quarterly back-catalogue audit: titles, thumbnails, pinned comments and descriptions drift over time.</li>
<li>Don't depend on one platform. An email newsletter of the same factual content is a backup audience, and the same content rules apply there.</li>
<li>Never imply SEBI approval: no SEBI logo, no "SEBI-compliant channel" badges.</li>
</ul>
<p class="prose asof">These habits are good practice, not legal requirements. {L()}</p>

<h2>Context: why scrutiny is high</h2>
<p class="prose">A CFA Institute study of Indian finfluencers found 6% were SEBI-registered in 2026, up from 2% in 2025. A third gave explicit stock recommendations. SEBI's 2025 investor survey found 80% of respondents prefer learning from short-form video. ({a(S["cfa26"],"summary")}) {L()}</p>
""")

# ---------------- REGISTRATION ----------------
comp = [
 ["Covers fund-review opinions","Yes","Yes","Partly: listed stocks only "+L(),"No "+L()],
 ["Paid advisory / wealth","Up to 300 clients or ₹3 cr fees","No client cap","Research only","Commission sales only"],
 ["Education","Graduate (any) or CFA charter","Principal officer: same","Graduate or CFA charter","None beyond exam"],
 ["Experience","None (since Dec 2024)","None for principal officer "+L(),"None (since Dec 2024)","None"],
 ["NISM exams","X-A + X-B (₹3,000 each)","X-A + X-B for advice staff","XV (₹1,500)","V-A (₹1,500)"],
 ["Deposit (lien to BSE)","₹1L ≤150 clients; ₹2L / ₹5L / ₹10L above","Same slabs","Same slabs","None"],
 ["SEBI fees","₹2,000 + ₹3,000; ₹1,000 per 5 yrs","₹10,000 + ₹15,000; ₹5,000 per 5 yrs","₹2,000 + ₹3,000; ₹1,000 per 5 yrs","ARN ₹3,000 + GST (AMFI)"],
 ["Client fee cap","₹1.51L/family/yr or 2.5% AUA","Same for individual/HUF clients","₹1.51L/family/yr","n/a (commission)"],
 ["Rough time to start "+G(),"3–6 months","4–8 months","2–4 months","3–6 weeks"],
 ["Public content","Allowed with disclosures","Same","Allowed; disclose on each public appearance","Allowed as AMC agent; ARN on handle"],
 ["Main catch","No distribution by you or family to your clients","Group-level client segregation","Can't advise on MFs","Conflicts with independent reviews; blocks IA"],
]
combos = [
 ["IA + RA (individual or partnership)","Allowed","IA and RA Reg 9 provisos, from 16 Dec 2024",C()],
 ["IA publishing research, no RA licence","Allowed","RA Reg 3(1) proviso, if RA Chapter III is followed",C()],
 ["Individual IA + MFD","Not allowed","IA Reg 22(1)",C()],
 ["Individual IA + family member as MFD","Not to your clients","IA Reg 22(2)",C()],
 ["Non-individual IA + group distributor","Allowed with client-level segregation","IA Reg 22(3)",C()],
 ["IA advising on existing regular plans","Allowed as a second opinion",a(S["second"],"Oct 2025 circular"),C()],
 ["Individual RA + MFD","Not allowed","RA Reg 26C",C()],
 ["Part-time IA/RA + unrelated job","Allowed, 75 clients max","Dec 2024 amendments",C()],
]
road = [
 ("Weeks 0–2: clean up content","Apply the checklist to existing videos. Drop finance-brand sponsorships tied to opinion content. Cost: nil."),
 ("Weeks 0–2: one legal consult","Have a securities lawyer review three sample videos and your revenue sources. Ask whether you're a part-time IA. ₹15,000–50,000 "+G()),
 ("Weeks 2–12: pass NISM X-A, then X-B","₹3,000 each "+C()+". Study time about 4–6 weeks each "+G()),
 ("Weeks 10–14: operating kit","Client agreement with MITC, risk profiling, suitability and advice records, grievance policy, website disclosures, fee schedule, KYC. ₹25,000–75,000 "+G()),
 ("Weeks 12–14: deposit and apply","₹1 lakh deposit with a lien to BSE's IAASB. Apply through the "+a("https://membershipraia.bseindia.com/","BSE IAASB portal")+" and pay ₹2,000. "+C()),
 ("Weeks 14–26: processing","IAASB recommends, SEBI grants, then you pay ₹3,000 plus IAASB fees "+G()+" on timing"),
 ("On grant: switch the channel over","Registration number on every handle and post, required disclaimers, PaRRVA before any performance figures, ad code from 7 Apr 2027. "+C()),
 ("Every year","Compliance audit (₹15,000–40,000 "+G()+"). NISM renewal on a 3-year cycle. Top up the deposit by slab. Convert at 300 clients or ₹3 cr fees."),
]
pages["registration.html"] = ("Registration", "Investment Adviser vs Research Analyst vs Mutual Fund Distributor compared, dual registration rules and a roadmap with costs.", f"""
<section class="hero">
<p class="eyebrow">Getting registered</p>
<h1>IA, RA or MFD: which one, and how</h1>
<p class="lede">For public fund reviews now and paid advice later, an individual Investment Adviser registration covers both. {L()} The entry bar dropped in Dec 2024, and ongoing compliance is the real cost.</p>
</section>
<h2>Side by side</h2>
{table(["","IA, individual","IA, company/LLP","Research Analyst","MF Distributor"], comp)}
<p class="prose asof">Sources: {a(S["iaregs"],"IA Regulations")}, {a(S["ia25"],"Nov 2025 amendment")}, {a(S["iafaq"],"SEBI IA FAQ")}, {a(S["iamc"],"IA master circular")}, {a(S["raregs"],"RA Regulations")}, {a(S["ramc"],"RA master circular")}, {a(S["nismcerts"],"NISM fees")}, {a(S["amfi"],"AMFI")}. Older BSE schedules list a ₹6,000 IAASB fee for individuals; it may be out of date. {G()}</p>

<h2>Holding more than one</h2>
{table(["Combination","Allowed?","Rule","Confidence"], combos)}

<h2>Why not RA first, or MFD?</h2>
<p class="prose"><strong>RA</strong> is cheaper (one exam) but covers only exchange-listed securities, not "exit this open-ended fund" opinions. You'd register and still be outside your licence for your core content. {L()} <strong>MFD</strong> is fastest, but you'd be paid by the AMCs you review, and the title "adviser" is barred to distributors (IA Reg 3(3)). {C()}</p>

<h2>Roadmap from zero</h2>
<p class="prose">Expect 4–7 months and roughly ₹1.5–2.5 lakh in year one, ₹1 lakh of which is the deposit you keep. {G()}</p>
<ol class="steps">{"".join(f"<li><strong>{t}</strong>{d}</li>" for t,d in road)}</ol>

<h2>Once registered, the channel changes</h2>
<ul class="prose">
<li>Registered name and number on every handle and post, from 1 May 2026 ({a(S["smp"],"circular")}) {C()}</li>
<li>Public appearances: disclose registration status and any financial interest (IA FAQ 29; RA Reg 21) {C()}</li>
<li>Past performance only through PaRRVA ({a(S["parrva"],"circular, 3 Aug 2026")}) {C()}</li>
<li>Common Advertisement Code from 7 Apr 2027: no testimonials, no assurances, post-reporting within 3 working days ({a(S["cac"],"summary")}) {L()}</li>
<li>No money from AMCs, brokers or distribution platforms; IA income is client fees only {L()}</li>
</ul>
""")

# ---------------- STUDY PLAN ----------------
exams = [
 [a(S["nismxa"],"NISM X-A"),"IA","100 Q × 1 mark, 2 hrs per "+a(S["nismxa_ann"],"Dec 2024 annexure")+"; a May 2025 pamphlet says 150 marks / 3 hrs","60%","25%","₹3,000",L()+" check before booking"],
 [a(S["nismxb"],"NISM X-B"),"IA","90 MCQs + 6 caselets × 5 sub-Q × 2 marks = 150 marks, 3 hrs","60%","25%","₹3,000",C()],
 [a(S["nismxc"],"NISM X-C"),"IA renewal (3 yrs)","~3 hrs video + 50 Q, 1 hr, online proctored","50%","None","₹2,500",C()],
 [a(S["nismxv"],"NISM XV"),"RA (optional)","Revised syllabus from 20 Jan 2026","60%","25%","₹1,500",C()],
 [a(S["nismva"],"NISM V-A"),"MFD (not your route)","100 Q, 2 hrs","50%","None","₹1,500",L()],
]
reading = [
 ["1","This site's What to say and Channel safety pages","Your daily rules",'<a href="what-to-say.html">Open</a>'],
 ["2","SEBI (Investment Advisers) Regulations, 2013","Reg 2(1)(l) media proviso; 2(1)(m) consideration; 3 nomenclature; 7 qualifications; 8 deposit; 13 conversion; 22 segregation",a(S["iaregs"],"SEBI PDF")],
 ["3","IA Master Circular, 6 Feb 2026","Fee modes and caps, advance fees, MITC, risk profiling, advertisement rules",a(S["iamc"],"Summary")],
 ["4","SEBI IA FAQ, Aug 2025","Fees, deposit, part-time IA, public appearances, conversion",a(S["iafaq"],"SEBI PDF")],
 ["5","Association circulars (Oct 2024, Jan 2025, May 2026)","Prohibited activities; the education definition; the 30-day lag",a(S["oct24"],"Oct 2024")+", "+a(S["jan25"],"Jan 2025")+", "+a(S["may26"],"May 2026")],
 ["6","SEBI (Research Analysts) Regulations, 2014","2(1)(wa) listed-only scope; 3(1) IA exemption; 21 public appearances; 26C",a(S["raregs"],"SEBI PDF")],
 ["7","Social-media disclosure circular, 26 Feb 2026","Handle and post disclosures",a(S["smp"],"SEBI")],
 ["8","Common Advertisement Code (from 7 Apr 2027)","What counts as an ad; testimonials; influencers",a(S["cac"],"Summary")],
 ["9","PaRRVA circular, 3 Aug 2026","Certified past performance",a(S["parrva"],"SEBI PDF")],
 ["10","Avadhut Sathe final order, 23 Oct 2026","Where education ended and advice began",a(S["sathe"],"Report")],
 ["11","SEBI (Mutual Funds) Regulations, 2026","The products you review",a(S["mf26"],"SEBI")],
 ["12","NISM X-A and X-B workbooks","The actual exam syllabus","Download from the NISM exam pages"],
]
weeks = [
 ["1","Rules for your channel","Read items 1, 5, 10; audit your last 10 videos",'<a href="quiz.html">Quiz</a>: aim for 13/15'],
 ["2","IA framework","Items 2 and 4; one-page notes on Regs 2, 3, 7, 8, 13, 22",'<a href="mock-test.html">Mock test</a> Section A, Q1–15'],
 ["3–6","NISM X-A","Workbook chapter by chapter with end-of-chapter questions","NISM mock test; book X-A at the end of week 6"],
 ["7–10","NISM X-B","Workbook; practise caselets (60 of 150 marks)","NISM mock test; book X-B at the end of week 10"],
 ["11","Operating rules","Items 3, 6, 7, 8, 9; draft your fee schedule and MITC checklist","Mock test Section B, Case 2"],
 ["12","Evaluation","Full mock test under exam conditions","30/50 or more to pass"],
]
pages["study-plan.html"] = ("Study plan", "Exam formats, reading list and a 12-week plan to pass NISM X-A and X-B for SEBI Investment Adviser registration.", f"""
<section class="hero">
<p class="eyebrow">Getting it passed</p>
<h1>12 weeks to NISM X-A and X-B</h1>
<p class="lede">About 8–10 hours a week {G()}. The NISM exams test financial planning and products broadly, but not the finfluencer and advertising rules. Study both tracks.</p>
</section>
<h2>Exams</h2>
{table(["Exam","For","Format","Pass","Negative","Fee","Confidence"], exams)}
<p class="prose asof">NISM publishes a free workbook with chapter-end questions for each exam, and mock tests on its portal ({a(S["nismxa_faq"],"X-A FAQ")}). {L()}</p>
<h2>Week by week</h2>
{table(["Weeks","Track","Do","Check yourself"], weeks)}
<h2>Reading list, in priority order</h2>
{table(["#","Read","Focus on","Link"], reading)}
<h2>Exam technique</h2>
<ul class="prose">
<li>Negative marking is 25%. Skip a question when you can't narrow it to two options. {L()}</li>
<li>Caselets in X-B are 60 of 150 marks. Practise reading the case once, then answering all five sub-questions. {L()}</li>
<li>Fees, slabs and dates change. Learn them from the current workbook edition, not from old notes or this site. {L()}</li>
</ul>
""")

# ---------------- MOCK TEST ----------------
pages["mock-test.html"] = ("Mock test", "Timed 50-mark mock test on SEBI rules for fund-review creators and Investment Advisers, with negative marking and answer review.", f"""
<section class="hero">
<p class="eyebrow">Evaluation</p>
<h1>Mock test: 50 marks, 60 minutes</h1>
<p class="lede">NISM X-B style: 30 MCQs (1 mark) and 2 caselets with 5 sub-questions each (2 marks). Wrong answers cost 25% of the question's marks. Pass at 30/50.</p>
</section>
<div id="start"><button class="btn" id="go" type="button">Start the 60-minute test</button> <a class="btn secondary" href="#" id="untimed">Practice without timer</a></div>
<div class="testbar" id="bar" hidden><span class="timer" id="timer" aria-live="off">60:00</span><div class="progress" aria-hidden="true"><div id="prog"></div></div><span id="count">0 / 40 answered</span><button class="btn" id="submit" type="button">Submit</button></div>
<div id="paper" hidden></div>
<div id="result" class="result" hidden aria-live="polite"></div>
""", f"""<script>
const MOCK={json.dumps(MOCK, ensure_ascii=False)};
const L="abcd"; const chosen={{}}; let timed=true, left=3600, tick=null, done=false;
const paper=document.getElementById("paper");
function esc(s){{return s.replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]))}}
function caseHTML(t){{let out="",ul=false;t.split("\\n").forEach(l=>{{if(l.startsWith("- ")){{if(!ul){{out+="<ul>";ul=true}}out+="<li>"+esc(l.slice(2))+"</li>"}}else{{if(ul){{out+="</ul>";ul=false}}if(l.trim())out+="<p>"+esc(l)+"</p>"}}}});return out+(ul?"</ul>":"")}}
function build(){{
  let h="<h2>Section A: multiple choice (1 mark each)</h2>"; let lastCase=null;
  MOCK.questions.forEach((q,i)=>{{
    if(q.section==="B"&&q.case!==lastCase){{ if(lastCase===null) h+="<h2>Section B: caselets (2 marks each)</h2>"; lastCase=q.case; h+="<div class='case'><h3>"+esc(q.case)+"</h3>"+caseHTML(MOCK.cases[q.case])+"</div>"; }}
    h+="<section class='q' id='q"+i+"'><h3>"+q.id+". "+esc(q.prompt)+"</h3>"+q.options.map((o,k)=>"<button type='button' class='opt' aria-pressed='false' data-q='"+i+"' data-k='"+k+"'>("+L[k]+") "+esc(o)+"</button>").join("")+"<button type='button' class='hint' data-clear='"+i+"'>Clear answer</button><div class='fb' id='fb"+i+"'></div></section>";
  }});
  paper.innerHTML=h;
  paper.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{{ if(done)return; const i=+b.dataset.q; chosen[i]=+b.dataset.k;
    paper.querySelectorAll(".opt[data-q='"+i+"']").forEach(x=>x.setAttribute("aria-pressed",x===b?"true":"false")); upd(); }});
  paper.querySelectorAll("[data-clear]").forEach(b=>b.onclick=()=>{{ if(done)return; const i=+b.dataset.clear; delete chosen[i];
    paper.querySelectorAll(".opt[data-q='"+i+"']").forEach(x=>x.setAttribute("aria-pressed","false")); upd(); }});
}}
function upd(){{const n=Object.keys(chosen).length;document.getElementById("count").textContent=n+" / "+MOCK.questions.length+" answered";document.getElementById("prog").style.width=(n/MOCK.questions.length*100)+"%";}}
function fmt(s){{return String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0")}}
function begin(t){{timed=t;document.getElementById("start").hidden=true;document.getElementById("bar").hidden=false;paper.hidden=false;build();upd();
  const T=document.getElementById("timer"); if(!timed){{T.textContent="Practice";return}}
  tick=setInterval(()=>{{left--;T.textContent=fmt(left);if(left<=0)submit(true)}},1000);}}
function submit(auto){{
  if(done)return; const un=MOCK.questions.length-Object.keys(chosen).length; const sb=document.getElementById("submit");
  if(!auto&&un>0&&sb.dataset.armed!=="1"){{sb.dataset.armed="1";sb.textContent="Submit with "+un+" unanswered?";setTimeout(()=>{{sb.dataset.armed="";sb.textContent="Submit"}},4000);return;}}
  done=true; clearInterval(tick);
  let score=0,a={{c:0,w:0,s:0}},secA=0,secB=0;
  MOCK.questions.forEach((q,i)=>{{
    const m=q.section==="A"?1:2, k=chosen[i];
    paper.querySelectorAll(".opt[data-q='"+i+"']").forEach((b,j)=>{{b.disabled=true;if(j===q.answer)b.classList.add("correct");if(j===k&&k!==q.answer)b.classList.add("wrong")}});
    let pts=0,verdict;
    if(k===undefined){{a.s++;verdict="<b>Skipped (0).</b> Answer: ("+L[q.answer]+")."}}
    else if(k===q.answer){{a.c++;pts=m;verdict="<b class='ok'>Correct (+"+m+").</b>"}}
    else{{a.w++;pts=-m/4;verdict="<b class='no'>Wrong ("+(-m/4)+").</b> Answer: ("+L[q.answer]+")."}}
    score+=pts; if(q.section==="A")secA+=pts; else secB+=pts;
    document.getElementById("fb"+i).innerHTML=verdict+" "+esc(q.why);
  }});
  const pass=score>=30, r=document.getElementById("result");
  r.innerHTML="<h2 style='margin-top:0'>Score: "+score.toFixed(2)+" / 50 "+(pass?"<span class='ok'>Pass</span>":"<span class='no'>Not yet</span>")+"</h2><p>Section A: "+secA.toFixed(2)+" / 30 · Section B: "+secB.toFixed(2)+" / 20 · Correct "+a.c+", wrong "+a.w+", skipped "+a.s+(timed?" · Time used "+fmt(3600-Math.max(left,0)):"")+"</p><p>"+(score>=40?"Ready: move on to NISM mocks and the operating kit.":pass?"Pass: re-read the pages behind each wrong answer.":"Re-read What to say and Registration, take the quiz, then retake in a week.")+"</p><p>Each question below shows the right answer and why.</p><button class='btn' type='button' onclick='location.reload()'>Retake</button>";
  r.hidden=false; r.scrollIntoView({{behavior:"smooth"}});
}}
document.getElementById("go").onclick=()=>begin(true);
document.getElementById("untimed").onclick=e=>{{e.preventDefault();begin(false)}};
document.getElementById("submit").onclick=()=>submit(false);
</script>""")

# ---------------- QUIZ ----------------
pages["quiz.html"] = ("Quiz", "15-question quiz on SEBI rules for finance creators with hints and explanations.", f"""
<section class="hero">
<p class="eyebrow">Quick check</p>
<h1>15-question quiz</h1>
<p class="lede">Pick an answer to see why. Aim for 13/15. Rules as of {ASOF}.</p>
</section>
<div class="testbar"><span id="score" aria-live="polite">0 / 0</span><div class="progress" aria-hidden="true"><div id="prog"></div></div></div>
<div id="qs"></div>
<div id="result" class="result" hidden aria-live="polite"></div>
""", f"""<script>
const DATA={json.dumps(QUIZ, ensure_ascii=False)};
const L="abcd"; let n=0,r=0;
function esc(s){{return s.replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]))}}
const box=document.getElementById("qs");
DATA.questions.forEach((q,i)=>{{
  const s=document.createElement("section");s.className="q";
  s.innerHTML="<h3>"+(i+1)+". "+esc(q.prompt)+"</h3>"+q.options.map((o,k)=>"<button type='button' class='opt' data-k='"+k+"'>("+L[k]+") "+esc(o)+"</button>").join("")+"<button type='button' class='hint'>Show hint</button><div class='fb' hidden></div>";
  const fb=s.querySelector(".fb"), hb=s.querySelector(".hint");
  hb.onclick=()=>{{fb.hidden=false;fb.textContent="Hint: "+q.hint;hb.hidden=true}};
  s.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{{
    s.querySelectorAll(".opt").forEach(x=>x.disabled=true);hb.hidden=true;
    const k=+b.dataset.k, ok=k===q.answer; s.querySelectorAll(".opt")[q.answer].classList.add("correct"); if(!ok)b.classList.add("wrong");
    n++; if(ok)r++; fb.hidden=false; fb.innerHTML=(ok?"<b class='ok'>Correct.</b> ":"<b class='no'>Not quite. The answer is ("+L[q.answer]+").</b> ")+esc(q.explanation);
    document.getElementById("score").textContent=r+" / "+n; document.getElementById("prog").style.width=(n/DATA.questions.length*100)+"%";
    if(n===DATA.questions.length){{const R=document.getElementById("result");R.hidden=false;
      R.innerHTML="<h2 style='margin-top:0'>You scored "+r+" / "+n+"</h2><p>"+(r>=13?"Strong. Try the <a href='mock-test.html'>mock test</a> next.":r>=9?"Passable. Re-read <a href='what-to-say.html'>What to say</a> for the ones you missed.":"Re-read the <a href='index.html'>home page</a> and <a href='what-to-say.html'>What to say</a>, then try again.")+"</p><button class='btn' type='button' onclick='location.reload()'>Try again</button>";}}
  }});
  box.appendChild(s);
}});
</script>""")

# ---------------- STAY UPDATED ----------------
feeds = [
 ["SEBI RSS feed","Press releases, circulars, orders",a(S["rss"],"sebi.gov.in/sebirss.xml")+": add it to any RSS reader","Daily skim",C()],
 ["SEBI circulars, filtered","Circulars for \"Investment Advisers\", \"Research Analysts\" and \"Intermediaries\"","sebi.gov.in → Legal → Circulars (filter by department/intermediary)","Weekly",L()],
 ["SEBI consultation papers","Proposals 1–3 months before they become rules","sebi.gov.in → Reports → Consultation Papers","Weekly",L()],
 ["SEBI board meeting press releases","Big decisions in one place","sebi.gov.in → Media → Press Releases (after each board meeting)","Each meeting",L()],
 ["SEBI enforcement orders","Where SEBI draws the education-advice line in real cases","sebi.gov.in → Enforcement → Orders (search \"investment adviser\", \"finfluencer\")","Monthly",L()],
 ["BSE IAASB / RAASB notices","Supervisory body updates: fees, audits, deadlines","bseindia.com IA/RA administration pages; portal: "+a("https://membershipraia.bseindia.com/","membershipraia.bseindia.com"),"Monthly once registered",L()],
 ["NISM","Exam syllabus revisions, fees, workbook editions",a(S["nismcerts"],"NISM certifications"),"Before booking an exam",C()],
 ["AMFI","Distributor and industry updates; returns data you cite","amfiindia.com","Monthly",L()],
 ["ASCI","Influencer advertising guidelines and complaint decisions","ascionline.in","Quarterly",L()],
]
timeline = [
 ["7 Apr 2027","Common Advertisement Code takes effect (Intermediaries Regs 16G–16Q)",a(S["cac"],"summary")],
 ["9 Nov 2026","RA amendment: call-recording relief for institutional clients",a(S["ra26"],"summary")],
 ["23 Oct 2026","Avadhut Sathe final order: ₹546.17 cr refund, ₹11.5 cr penalties",a(S["sathe"],"report")],
 ["8 Oct 2026","Common Advertisement Code notified",a(S["cac"],"summary")],
 ["3 Aug 2026","PaRRVA enrolment deadline for past-performance claims",a(S["parrva"],"circular")],
 ["1 Jul 2026","30-day price-data lag replaces three months for \"education\"",a(S["may26"],"summary")],
 ["1 May 2026","Registered name and number required on social media",a(S["smp"],"circular")],
 ["1 Apr 2026","SEBI (Mutual Funds) Regulations, 2026 replace the 1996 Regulations",a(S["mf26"],"SEBI")],
 ["25 Mar 2026","SEBI–Google partnership on finfluencers announced",a(S["google26"],"summary")],
 ["6 Feb 2026","New IA and RA master circulars",a(S["iamc"],"IA")+" · "+a(S["ramc"],"RA")],
 ["25 Nov 2025","IA and RA qualification overhaul (graduate or CFA + NISM)",a(S["ia25"],"SEBI")],
 ["Oct 2025","IAs may give a second opinion on existing distribution assets",a(S["second"],"SEBI")],
 ["31 Jul 2025","Meta requires SEBI verification for investment ads in India",a(S["meta"],"report")],
 ["2 Apr 2025","Advance fees allowed for up to one year",a(S["adv"],"summary")],
 ["29 Jan 2025","FAQs define \"engaged solely in education\" (3-month lag)",a(S["jan25"],"SEBI")],
 ["16 Dec 2024","IA/RA overhaul: deposit replaces net worth, part-time category, IA+RA allowed",a(S["dec24"],"report")],
 ["22 Oct 2024","Association rules circular",a(S["oct24"],"SEBI")],
 ["29 Aug 2024","Intermediaries Reg 16A in force",a(S["oct24"],"SEBI")],
]
pages["stay-updated.html"] = ("Stay updated", "Official feeds, routine and rule-change timeline to stay current on SEBI rules for finance creators and investment advisers.", f"""
<section class="hero">
<p class="eyebrow">Staying current</p>
<h1>Stay updated in 20 minutes a week</h1>
<p class="lede">These rules changed at least eight times between Dec 2024 and Oct 2026. Rely on official sources, and check secondary summaries against the original.</p>
</section>
<h2>Where to watch</h2>
{table(["Source","What you get","Where","How often","Confidence"], feeds)}

<h2>Routine</h2>
<ol class="steps">
<li><strong>Daily (2 min):</strong> skim the SEBI RSS feed for "adviser", "research analyst", "intermediar", "influencer", "advertisement" and "mutual fund".</li>
<li><strong>Weekly (15 min):</strong> open any matching circular or consultation paper and note effective dates. Check whether your phrase bank or checklist needs a change.</li>
<li><strong>Monthly (30 min):</strong> read one recent SEBI order involving unregistered advice. Note what content SEBI relied on. Update this site's timeline and quiz if a number changed.</li>
<li><strong>Quarterly (2 hrs):</strong> audit your back catalogue against the current checklist. Re-check ASCI guidelines and platform ad policies.</li>
<li><strong>Before any change to the channel's business model</strong> (memberships, sponsors, courses): a short call with your compliance professional.</li>
</ol>
<p class="prose asof">The routine is a suggestion. {G()} The feeds are official. {C()}</p>

<h2>Set up alerts</h2>
<ul class="prose">
<li>Add {a(S["rss"],"SEBI's RSS feed")} to a reader (Feedly, Inoreader or any email-RSS tool).</li>
<li>Create web alerts for "SEBI investment adviser circular", "SEBI finfluencer" and "NISM X-A syllabus".</li>
<li>Watch this repository on GitHub. When you update the site, the commit history becomes your compliance log.</li>
</ul>

<h2>Rule-change timeline</h2>
{table(["Date","Change","Source"], timeline)}
""")

# ---------------- SOURCES ----------------
src_rows = [
 ["Association rules circular, 22 Oct 2024",a(S["oct24"],"sebi.gov.in")],
 ["FAQs on association rules, 29 Jan 2025",a(S["jan25"],"sebi.gov.in")],
 ["30-day price-data lag, 8 May 2026 (secondary summary)",a(S["may26"],"TaxGuru")],
 ["SEBI (Investment Advisers) Regulations, 2013, consolidated",a(S["iaregs"],"SEBI PDF")],
 ["IA (Second Amendment) Regulations, 2025",a(S["ia25"],"sebi.gov.in")],
 ["Dec 2024 IA/RA amendments (report)",a(S["dec24"],"The Week / PTI")],
 ["SEBI (Research Analysts) Regulations, 2014, consolidated",a(S["raregs"],"SEBI PDF")],
 ["SEBI IA FAQ, Aug 2025",a(S["iafaq"],"SEBI PDF")],
 ["IA Master Circular, 6 Feb 2026 (summary)",a(S["iamc"],"Taxmann")],
 ["RA Master Circular, 6 Feb 2026",a(S["ramc"],"TaxGuru PDF")],
 ["Advance fees up to one year, 2 Apr 2025",a(S["adv"],"TaxGuru")],
 ["Social-media disclosure circular, 26 Feb 2026",a(S["smp"],"sebi.gov.in")],
 ["PaRRVA circular, 3 Aug 2026",a(S["parrva"],"SEBI PDF")],
 ["Common Advertisement Code (summary)",a(S["cac"],"Fox Mandal")],
 ["IA second-opinion circular, Oct 2025",a(S["second"],"sebi.gov.in")],
 ["SEBI (Mutual Funds) Regulations, 2026",a(S["mf26"],"sebi.gov.in")],
 ["Avadhut Sathe final order, 23 Oct 2026",a(S["sathe"],"LiveLaw")],
 ["RA call-recording amendment, 2026",a(S["ra26"],"CorpLaw Updates")],
 ["Older BSE membership fees (may be outdated)",a(S["basl"],"TaxGuru")],
 ["1.33 lakh items escalated by 28 Feb 2026",a(S["takedown133"],"TaxGuru")],
 ["1.2 lakh+ posts removed (Mar 2026)",a(S["takedown120"],"Tribune / ANI")],
 ["70,000 handles/posts removed by Mar 2025",a(S["takedown70"],"Business Standard / PTI")],
 ["Meta SEBI verification for investment ads",a(S["meta"],"Storyboard18")],
 ["Google/YouTube India financial-services verification",a(S["googleads"],"MediaNama")],
 ["SEBI–Google partnership, 25 Mar 2026 (summary)",a(S["google26"],"Mondaq")],
 ["ASCI 2023 finfluencer rules",a(S["asci23"],"Outlook Business")],
 ["ASCI Apr 2025 refinement",a(S["asci25"],"Campaign India")],
 ["CFA Institute 2026 study and SEBI investor survey (summary)",a(S["cfa26"],"Somesh Renganathan")],
 ["NISM exam pages",a(S["nismxa"],"X-A")+" · "+a(S["nismxb"],"X-B")+" · "+a(S["nismxc"],"X-C")+" · "+a(S["nismxv"],"XV")+" · "+a(S["nismva"],"V-A")+" · "+a(S["nismcerts"],"fees")],
 ["AMFI ARN fees",a(S["amfi"],"amfiindia.com")],
 ["SEBI RSS",a(S["rss"],"sebi.gov.in")],
]
pages["sources.html"] = ("Sources", "Regulations, circulars and reports used on this site.", f"""
<section class="hero"><p class="eyebrow">References</p><h1>Sources</h1>
<p class="lede">Primary SEBI and NISM documents where available. Secondary summaries are marked, so check them against the original before relying on them.</p></section>
{table(["Document","Link"], src_rows)}
<h2>Questions for a lawyer</h2>
<ol class="prose">
<li>Do YouTube ad revenue, memberships or sponsorships count as "consideration" under IA Reg 2(1)(m)?</li>
<li>Does the IA "widely available public media" proviso cover your current fund opinions, and do RA rules reach comments on stocks inside fund portfolios?</li>
<li>Is backward-looking critique ("bought too late") a "recommendation" under the Reg 16A rules?</li>
<li>Is a monetised channel "other business" that makes you a part-time IA (75-client cap)?</li>
<li>Which revenue lines may an IA keep: YouTube ads, non-financial brand deals, paid courses?</li>
<li>Does the IA research exemption cover model portfolios and stock calls?</li>
<li>How will the Common Advertisement Code treat videos with a "book a consultation" call to action?</li>
</ol>
""")

for fname,(title,desc,body,*js) in pages.items():
    open(os.path.join(OUT,fname),"w",encoding="utf-8").write(page(fname,title,body,desc,js[0] if js else ""))
open(os.path.join(OUT,".nojekyll"),"w").write("")
open(os.path.join(OUT,"404.html"),"w",encoding="utf-8").write(page("404.html","Not found","<h1>Page not found</h1><p><a href='index.html'>Back to the home page</a></p>","Not found"))
print("built", len(pages), "pages")
