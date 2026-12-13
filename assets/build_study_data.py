# -*- coding: utf-8 -*-
"""
Bundles data/vocab_cards.json + 1984 reading companion + SSCI phrasebank + 90s Feynman prompts
into assets/study_data.js so workbench.html works 100% offline even via file:/// double-click.
"""

from __future__ import annotations
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CARDS_JSON = BASE_DIR / "data" / "vocab_cards.json"
OUT_JS = BASE_DIR / "assets" / "study_data.js"

CHAPTERS_1984 = [
    {"id": "p1c1", "part": "Part One", "title": "Ch 1 · Victory Mansions, Telescreen & The Secret Diary", "words": ["sordid", "inscrutable", "aquiline", "posterity", "vile", "tremor"], "prompt": "Why is keeping a blank paper diary such a subversive act for Winston in Chapter 1, even though there are technically 'no laws' left in Oceania?"},
    {"id": "p1c2", "part": "Part One", "title": "Ch 2 · The Parsons Children & 'Thoughtcrime IS Death'", "words": ["saboteur", "apathy", "unorthodoxy", "boisterous", "annihilate"], "prompt": "How does the Party turn children into informants, and what does Winston mean by 'Thoughtcrime does not entail death: thoughtcrime IS death'?"},
    {"id": "p1c3", "part": "Part One", "title": "Ch 3 · The Golden Country & Doublethink Introduced", "words": ["obliterate", "immutable", "repudiate", "reproach", "labyrinthine"], "prompt": "Explain 'Doublethink' in your own English. Why does total control over the present require constant alteration of the past?"},
    {"id": "p1c4", "part": "Part One", "title": "Ch 4 · Ministry of Truth & History as a Palimpsest", "words": ["palimpsest", "rectify", "multifarious", "pneumatic"], "prompt": "Orwell writes: 'All history was a palimpsest, scraped clean and reinscribed.' Compare Oceania's centralized archives with modern immutable ledgers in cross-border finance."},
    {"id": "p1c5", "part": "Part One", "title": "Ch 5 · Canteen Talk with Syme: Shrinking Vocabulary", "words": ["orthodoxy", "heresy", "sanguine", "pedantic"], "prompt": "Syme argues that destroying words narrows the range of human thought. Do you agree that our cognitive boundaries are set by our vocabulary?"},
    {"id": "p1c6", "part": "Part One", "title": "Ch 6 · Katharine & The Party's War on Private Emotion", "words": ["austere", "frigid", "licit"], "prompt": "Why does an authoritarian regime treat private emotional loyalty and romance as a political threat?"},
    {"id": "p1c7", "part": "Part One", "title": "Ch 7 · 'Hope Lies in the Proles' & The Photograph Proof", "words": ["proletariat", "categorical", "subversive", "heretical"], "prompt": "Explain the collective-action paradox of the proles: 'Until they become conscious they will never rebel, and until after they have rebelled they cannot become conscious.'"},
    {"id": "p1c8", "part": "Part One", "title": "Ch 8 · Prole Quarters, Antique Shop & The Coral Paperweight", "words": ["clandestine", "squalid", "reverie", "antiquity"], "prompt": "What does the glass paperweight symbolize for Winston inside a world where physical artifacts of the past are systematically obliterated?"},
    {"id": "p2c1", "part": "Part Two", "title": "Ch 1–2 · 'I Love You' & Meeting in the Countryside", "words": ["furtive", "guile", "incredulous"], "prompt": "How does Julia's practical, everyday rebellion differ from Winston's ideological obsession with historical truth?"},
    {"id": "p2c3", "part": "Part Two", "title": "Ch 3–4 · The Sanctuary Above Mr. Charrington's Shop", "words": ["haven", "ephemeral", "folly"], "prompt": "Why do both Winston and Julia feel from the beginning that their sanctuary is ephemeral and doomed ('We are the dead')?"},
    {"id": "p2c5", "part": "Part Two", "title": "Ch 5–6 · Syme Vaporized & O'Brien's Invitation", "words": ["efface", "conspiratorial", "portentous"], "prompt": "Why was Syme—an ardent supporter of Newspeak—vaporized anyway? What does that reveal about intelligence under orthodoxy?"},
    {"id": "p2c7", "part": "Part Two", "title": "Ch 7–8 · Childhood Memories & Joining the Brotherhood", "words": ["impunity", "irrevocable", "complicity"], "prompt": "Why does Winston believe that staying human—even if it achieves zero external political result—still matters?"},
    {"id": "p2c9", "part": "Part Two", "title": "Ch 9 · Goldstein's Book (GRE/GMAT Political-Economy Peak!)", "words": ["oligarchy", "hierarchy", "perpetuate", "stratification"], "prompt": "Summarize Goldstein's economic argument: why does the super-state use perpetual warfare to burn economic surplus rather than raise living standards?"},
    {"id": "p2c10", "part": "Part Two", "title": "Ch 10 · The Voice Behind the Engraving", "words": ["irony", "inevitable", "shatter"], "prompt": "Reflect on the dramatic collapse of their private world at the end of Part Two."},
    {"id": "p3c1", "part": "Part Three", "title": "Ch 1–2 · Ministry of Love & '2 + 2 = 5'", "words": ["inquisitor", "fallacious", "solipsism"], "prompt": "What is 'collective solipsism' in O'Brien's argument, and why is defending objective empirical reality ('2 + 2 = 4') central to scientific and economic thought?"},
    {"id": "p3c3", "part": "Part Three", "title": "Ch 3–4 · The Metaphysics of Pure Power", "words": ["omnipotent", "intransigent", "degradation"], "prompt": "How does O'Brien distinguish Oceania's pursuit of power from historical dictatorships or utilitarian regimes?"},
    {"id": "p3c5", "part": "Part Three", "title": "Ch 5–6 · Room 101 & The Chestnut Tree Café", "words": ["betrayal", "hollow", "capitulate"], "prompt": "Why was breaking Winston's inner loyalty more important to the Party than simply executing him?"},
    {"id": "appx", "part": "Appendix", "title": "Appendix · The Principles of Newspeak (Academic Prose Gem)", "words": ["euphony", "circumlocution", "ideological"], "prompt": "Notice that the Appendix is written in the past tense ('Newspeak WAS the official language...'). What subtle hope did Orwell hide in that verb tense?"},
]

SYNTACTIC_SAMPLES = [
    {
        "title": "1984 · Part 1 Ch 1 — Atmosphere & Contrast",
        "raw": "Outside, even through the shut window-pane, the world looked cold. Down in the street little eddies of wind were whirling dust and torn paper into spirals, and though the sun was shining and the sky a harsh blue, there seemed to be no colour in anything, except the posters that were plastered everywhere.",
        "highlighted": "<span class='mod'>(Outside, even through the shut window-pane,)</span> <span class='core'>the world looked cold</span>. <span class='mod'>(Down in the street)</span> <span class='core'>little eddies of wind were whirling dust and torn paper</span> <span class='mod'>(into spirals)</span>, and <span class='pivot'>[though]</span> <span class='mod'>(the sun was shining and the sky a harsh blue,)</span> <span class='core'>there seemed to be no colour</span> <span class='mod'>(in anything, except the posters that were plastered everywhere)</span>.",
        "takeaway": "母语快速阅读秘诀：眼睛只锚定 3 组主干（the world looked cold → eddies were whirling dust → there seemed to be no colour），碰到让步路标词 [though] 自动预判后半句出现反差，零中文翻译即可瞬间成像。"
    },
    {
        "title": "1984 · Part 1 Ch 3 — Definition of Doublethink (GRE 长难排比句典范)",
        "raw": "To know and not to know, to be conscious of complete truthfulness while telling carefully constructed lies, to hold simultaneously two opinions which cancelled out, knowing them to be contradictory and believing in both of them, to use logic against logic, to repudiate morality while laying claim to it...",
        "highlighted": "<span class='core'>To know and not to know</span>, <span class='core'>to be conscious</span> <span class='mod'>(of complete truthfulness)</span> <span class='pivot'>[while]</span> <span class='mod'>(telling carefully constructed lies)</span>, <span class='core'>to hold</span> <span class='mod'>(simultaneously)</span> <span class='core'>two opinions</span> <span class='mod'>(which cancelled out, knowing them to be contradictory and believing in both of them)</span>, <span class='core'>to use logic</span> <span class='mod'>(against logic)</span>, <span class='core'>to repudiate morality</span> <span class='pivot'>[while]</span> <span class='mod'>(laying claim to it)</span>...",
        "takeaway": "百词长句拆解：本质上只是 5 个并列不定式（To know / to be conscious / to hold / to use / to repudiate）+ [while] 引导的同步对立动作。在 GRE/GMAT 阅读里抓住并列动词头，超长句瞬间缩成一行提纲。"
    },
    {
        "title": "SSCI / BIS Style — Cross-Border Settlement Identification",
        "raw": "While proponents tout wholesale CBDCs as a panacea for correspondent-banking frictions, our difference-in-differences estimates reveal that liquidity fragmentation across disparate legal jurisdictions attenuates cost savings unless atomic payment-versus-payment interoperability is enforced.",
        "highlighted": "<span class='pivot'>[While]</span> <span class='mod'>(proponents tout wholesale CBDCs as a panacea for correspondent-banking frictions,)</span> <span class='core'>our difference-in-differences estimates reveal that liquidity fragmentation</span> <span class='mod'>(across disparate legal jurisdictions)</span> <span class='core'>attenuates cost savings</span> <span class='pivot'>[unless]</span> <span class='mod'>(atomic payment-versus-payment interoperability is enforced)</span>.",
        "takeaway": "典型金融顶刊长句：[While] 前面全是“靶子观点（让步铺垫）”，真正的核心结论在主句动词 reveal 之后：liquidity fragmentation attenuates cost savings，再接 [unless] 给出边界条件。"
    }
]

PHRASEBANK = [
    {"section": "1. Abstract & Contribution", "en": "This paper investigates the extent to which [regulated stablecoins / wholesale CBDCs] mitigate [cross-border FX settlement frictions].", "note": "开篇第一句锁定核心因果问题"},
    {"section": "1. Abstract & Contribution", "en": "A one-standard-deviation increase in [on-chain settlement share] is associated with a [XX-basis-point] decline in [effective transaction costs].", "note": "SSCI 必备：汇报经济显著性（Economic Magnitude）"},
    {"section": "2. Intro & Research Gap", "en": "Despite decades of modernization, cross-border payments remain plagued by opaque FX markups, intermediary fees, and multi-day settlement latency.", "note": "精准引入传统代理行（Correspondent Banking）痛点"},
    {"section": "2. Intro & Research Gap", "en": "While prior studies predominantly focus on [speculative volatility], the [payment-versus-payment settlement efficiency channel] remains largely unexplored.", "note": "优雅切出文献缺口（Research Gap）"},
    {"section": "3. Econometric Identification", "en": "To address potential reverse causality and omitted-variable bias, we exploit the staggered rollout of [MiCA] in a difference-in-differences (DiD) framework.", "note": "回应内生性（Endogeneity）标准范式"},
    {"section": "3. Econometric Identification", "en": "Our identification strategy is predicated on the parallel-trends assumption prior to the regulatory shock.", "note": "用 predicated on 替代低阶 based on"},
    {"section": "4. Results & Mechanism", "en": "To elucidate the underlying economic mechanism, we decompose total settlement cost into [on-ramp spread, gas fee, and inventory risk premium].", "note": "机制检验过渡神句（elucidate the mechanism）"},
    {"section": "4. Results & Mechanism", "en": "Cross-sectional heterogeneity tests corroborate the [liquidity-buffer channel], particularly during episodes of heightened dollar funding stress.", "note": "异质性检验印证假说（corroborate）"},
    {"section": "5. Robustness & Policy", "en": "Our baseline estimates survive a battery of robustness checks, including placebo windows and alternative bandwidths, ruling out arbitrary threshold effects.", "note": "稳健性检验一网打尽句"},
    {"section": "5. Robustness & Policy", "en": "While atomic settlement ameliorates Herstatt counterparty risk, it necessitates intraday liquidity buffers commensurate with peak redemption velocity.", "note": "ECB / BIS 级金融稳定政策升华句"},
]

SPEAKING_PROMPTS = [
    {"cat": "1984 原著思辨", "q": "Explain 'Doublethink' and 'history as a palimpsest' in 1984. How does centralized control over historical records contrast with immutable distributed ledgers?"},
    {"cat": "1984 原著思辨", "q": "In Chapter 5, Syme claims that shrinking vocabulary eliminates the capacity for heretical thought. Give your critique with an example."},
    {"cat": "雅思 Part 3 高频", "q": "Do you think cashless and digital payment systems bring more economic efficiency, or do they pose unacceptable risks to personal privacy?"},
    {"cat": "雅思 Part 3 高频", "q": "Why do financial crises often catch both regulators and ordinary investors off guard despite sophisticated mathematical models?"},
    {"cat": "APS 全英专业面谈", "q": "[Econometrics] Explain the Gauss-Markov assumptions for OLS and what happens to your estimator when omitted-variable bias or heteroskedasticity is present."},
    {"cat": "APS 全英专业面谈", "q": "[International Finance & Settlement] Walk me through how traditional SWIFT correspondent banking settles a EUR/USD payment versus how a tokenized stablecoin rail settles it."},
    {"cat": "APS 全英专业面谈", "q": "[Derivatives & CFA] What is the intuition behind no-arbitrage pricing and covered interest rate parity? When can parity break down in real markets?"},
    {"cat": "慕尼黑 HiWi / 学生工面试", "q": "[LMU / ifo Institute HiWi] Tell me about an empirical research question in finance/economics you are passionate about, the data you would collect, and how you would clean and model it in Python."},
    {"cat": "慕尼黑 HiWi / 学生工面试", "q": "[Allianz / FinTech Werkstudent] Suppose you notice an abrupt 150-bps de-pegging in a euro stablecoin liquidity pool. How would you investigate the root cause using Python and SQL?"},
]


def main() -> None:
    OUT_JS.parent.mkdir(parents=True, exist_ok=True)
    cards = json.loads(CARDS_JSON.read_text(encoding="utf-8"))
    payload = {
        "cards": cards,
        "chapters1984": CHAPTERS_1984,
        "syntacticSamples": SYNTACTIC_SAMPLES,
        "phrasebank": PHRASEBANK,
        "speakingPrompts": SPEAKING_PROMPTS,
    }
    js_content = (
        "// Auto-generated by assets/build_study_data.py — works offline via file:// and http://\n"
        "window.ENGLISH_OS_DATA = "
        + json.dumps(payload, ensure_ascii=False, indent=2)
        + ";\n"
    )
    OUT_JS.write_text(js_content, encoding="utf-8")
    print(f"[OK] Bundled study data -> {OUT_JS}")


if __name__ == "__main__":
    main()
