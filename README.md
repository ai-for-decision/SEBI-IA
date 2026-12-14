# SEBI-IA: a fund-review creator's SEBI handbook

A guide for creators who review Indian mutual funds on YouTube, Instagram, X, Threads and LinkedIn, and who plan to become SEBI-registered Investment Advisers. It covers what to say, how to stay within the rules, how to register, and a plan to pass the NISM exams.

**Website:** https://ai-for-decision.github.io/SEBI-IA/

**Rules as of 11 Dec 2026. This is research, not legal advice.** Confirm the "Questions for a lawyer" on the Sources page with a securities lawyer or compliance professional before acting on them.

## Bottom line

- Calling fund reviews "education" is no legal cover. Since 1 Jul 2026, the education test bars naming securities alongside price data from the preceding **30 days** (it was 3 months) in a way that implies advice.
- The best single registration for both public fund reviews and later paid advice is **individual Investment Adviser (IA)**: graduate or CFA charter + NISM X-A and X-B + ₹1 lakh deposit.
- An individual IA cannot also be a mutual fund distributor, and neither can family members for the IA's clients.

## Website

The `docs/` folder is a static site for GitHub Pages with six sections: Home, What to say (switchable between unregistered and registered), Channel safety, Get registered (how to apply, timeline, a one-time vs recurring cost calculator, combining registrations), Study & tests (study plan, quiz, timed mock test) and Stay updated. To publish it, open Settings → Pages, choose "Deploy from a branch", then select `main` and `/docs`.

To rebuild after editing content: `python3 scripts/build_site.py docs docs/assets/mock.json quiz/quiz.json`

## Contents

| Folder | File | What it is |
| --- | --- | --- |
| `study/` | [study-resources.md](study/study-resources.md) | Exam formats and fees, prioritised reading list of SEBI and NISM sources, a 12-week study plan |
| `evaluation/` | [mock-test-paper.md](evaluation/mock-test-paper.md) | 50-mark, 60-minute mock paper in NISM X-B style: 30 MCQs + 2 caselets, with negative marking |
| `evaluation/` | [answer-key.md](evaluation/answer-key.md) | Answers with reasons and the rule behind each, plus grading bands |
| `quiz/` | [quiz.html](quiz/quiz.html) | 15-question interactive quiz with hints and explanations; open it in any browser |
| `quiz/` | [quiz.md](quiz/quiz.md) / [quiz.json](quiz/quiz.json) | The same quiz as readable markdown and as data |

## How to use it

1. Read the website's What to say, Channel safety and Registration pages.
2. Take the quiz cold to see where you stand.
3. Follow the 12-week plan in `study/`.
4. Sit the mock paper under exam conditions in week 12. Score 30/50 or more to pass.

## Confidence tags

Claims on the website carry a tag. **(Certain)** means the claim was read in the regulation or circular. **(Likely)** means it is a strong inference. **(Guessing)** means it fills a gap and should be verified.

## Keeping it current

SEBI changed these rules at least eight times between Dec 2024 and Oct 2026. When a circular changes a number used here, update `scripts/build_site.py`, `quiz/quiz.json` and the evaluation files together, then rebuild the site.
