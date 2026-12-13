# 跨境结算 & 金融经济学 SSCI 论文母语骨架句型库（Academic Phrasebank）

> **目标期刊对标**：*Finance Research Letters (FRL)* · *Economics Letters (EL)* · *JIFMIM* · *IRFA* · *Journal of Economic Perspectives (JEP)* · *BIS / ECB Working Papers*
> **使用法则**：每周用“三遍逆向拆解法”读完一篇英文文献后，在 Pass 3 专门摘取 **不带特定数据、可跨题迁移的母语学术句型骨架** 补充至文末。大三写论文时直接像拼积木一样组合！

---

## 1. Abstract & Core Contribution（摘要与核心边际贡献）

* **点明研究核心问题**：
  * `This paper investigates the extent to which [tokenized settlement rails / regulated stablecoins] mitigate [cross-border foreign-exchange settlement frictions].`
  * `Using high-frequency transaction-level data from [2022 to 2026], we examine how [regulatory clarity under MiCA] shapes [euro-denominated stablecoin liquidity and peg stability].`
* **量化实证发现（SSCI 审稿人最看重“经济显著性 Economic Magnitude”而非只报显著星号！）**：
  * `We document a statistically and economically significant reduction in [settlement latency / bid-ask spreads]: a one-standard-deviation increase in [on-chain settlement share] is associated with a [XX-basis-point] decline in [effective cross-currency transaction costs].`
* **一句话锚定文献贡献**：
  * `Our findings bridge the gap between traditional market-microstructure literature on correspondent banking and emerging empirical research on decentralized payment infrastructures.`

---

## 2. Introduction: Motivating Friction & Research Gap（痛点切入与文献缺口）

* **引入现实痛点（Correspondent Banking vs. On-Chain Rails）**：
  * `Despite decades of technological modernization, cross-border wholesale and retail payments remain plagued by high intermediary fees, opaque FX markups, and multi-day settlement delays.`
  * `While proponents tout [wholesale CBDCs / stablecoins] as a panacea for cross-border frictions, systematic empirical evidence on their real-world liquidity resilience under market stress remains scarce (or equivocal).`
* **礼貌且精准地指出前人文献不足（不贬低前人，但亮出 Gap）**：
  * `Prior studies predominantly focus on [crypto-asset speculative volatility], leaving the [payment-versus-payment settlement efficiency channel] largely unexplored.`
  * `Although [Author (Year)] provide foundational theoretical insights into [CBDC interoperability], empirical identification has been hampered by [data granularity constraints].`

---

## 3. Data & Econometric Identification（数据构建与计量识别策略 —— 直通山大计量课 & LMU 申请）

* **说明识别挑战（内生性 Endogeneity 预判）**：
  * `A naive OLS regression of [settlement cost] on [stablecoin adoption] would likely suffer from reverse causality and omitted-variable bias, as corridors with higher baseline institutional quality may simultaneously exhibit lower fees and faster digital adoption.`
* **亮出准自然实验 / 双重差分（DID）或工具变量（IV）**：
  * `To establish causality, we exploit the staggered implementation of [the EU's MiCA stablecoin regime] as an exogenous quasi-natural experiment in a difference-in-differences (DiD) framework.`
  * `Our identification strategy is predicated on the parallel-trends assumption: absent the regulatory shock, treated and control currency corridors would have evolved along parallel trajectories.`
* **控制固定效应与聚类标准误（FRL 标准写法）**：
  * `All specifications include [corridor fixed effects] to absorb time-invariant bilateral characteristics and [day/month fixed effects] to control for global macroeconomic shocks, with standard errors double-clustered at the [corridor and date] dimensions.`

---

## 4. Empirical Results & Mechanism Channels（基准回归与机制检验）

* **汇报基准结果**：
  * `Table 2 reports our baseline estimates. Across all columns, the coefficient on [Post × Treated] enters negatively and is statistically significant at the 1% level.`
  * `This effect is not attenuated when we control for [VIX volatility, bilateral trade volume, and short-term interest-rate differentials].`
* **拆解内在传导机制（Mechanism / Elucidating the Channel）**：
  * `To elucidate the underlying economic mechanism, we decompose total settlement cost into [on-ramp FX spread, network gas fee, and liquidity provider inventory premium].`
  * `Cross-sectional heterogeneity tests corroborate the [inventory-risk channel]: the cost reduction is markedly more pronounced during [overlapping vs. non-overlapping banking hours / periods of heightened dollar funding stress].`

---

## 5. Robustness Checks & Policy Implications（稳健性检验与欧洲央行/监管启示）

* **连环稳健性排雷句**：
  * `Our baseline findings survive a battery of robustness checks, including placebo event windows, alternative propensity-score-matched control groups, and excluding outlier de-pegging episodes.`
  * `To rule out the concern that our results are driven by an arbitrary cutoff threshold, we re-estimate the model across alternative bandwidths.`
* **升华政策含义（对标 ECB / BIS 语调）**：
  * `From a financial-stability perspective, our results underscore a crucial trade-off: while atomic on-chain settlement ameliorates Herstatt counterparty risk, it necessitates real-time intraday liquidity buffers commensurate with peak redemption velocity.`

---

## 6. 个人每周外刊 & SSCI 摘录槽（Weekly Phrase Mining Log）

| 日期 | 来源刊物（*Economist* / *BIS* / *FRL* / *JEP*） | 原句摘录（重点标粗动词与逻辑连接词） | 可迁移到我论文的哪个部分？ |
| :--- | :--- | :--- | :--- |
| 2026-12-13 | 示例 (*BIS Quarterly Review*) | *"Fragmented technical standards **threaten to entrench** walled gardens rather than **fostering** seamless cross-border interoperability."* | Intro 讨论稳定币/CBDC 碎片化痛点 |
