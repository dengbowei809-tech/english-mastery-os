# English Mastery OS（母语化英语复利实战仓）

专为 **山东大学数智金融 → 慕尼黑双雄（LMU `Economics` / TUM `M&T`）→ 跨境结算 SSCI 科研 & 欧洲职场** 打造的一体化英语训练工作区。

> **核心理念**：用母语者的**词根形态网络 + 英英情感极性 + 语境词块**内化 IELTS / GMAT / GRE 词汇；以乔治·奥威尔 **《1984》** 作为第一本破冰英文原著；用 **90 秒费曼复述** 打通阅读输入、雅思口语、APS 全英专业课面谈与慕尼黑学生工面试。

---

## 目录结构

| 路径 | 用途说明 |
| :--- | :--- |
| `workbench.html` | **本地交互式英语训练工作台**（无需联网配置，双击即可在浏览器打开；也支持 `python start.py` 启动本地持久化服务） |
| `start.py` | 一键启动本地工作台服务（自动打开浏览器，支持将打卡状态同步写入本地 JSON） |
| `PROGRESS.md` | 每日 60 分钟巡航打卡表、《1984》全书 24 章进度与标化里程碑 |
| `anki/build_anki_deck.py` | 母语级 Cloze 挖空制卡脚本（含 **CFA 熟词锚点 → GRE/GMAT 词簇** + **《1984》Part 1 高频词** + **雅思/学术词伙**） |
| `anki/cfa_gre_1984_cloze_deck.tsv` | 生成好的 **Anki 一键导入牌组文件**（支持 Anki 桌面端 / AnkiDroid 直接导入） |
| `reading_1984/part1_companion_guide.md` | **《1984》第一部（Ch 1–8）母语伴读手册**：章前扫障英英词、奥威尔长句主干切分、每章 90 秒费曼思辨题 |
| `ssci_corpus/cross_border_settlement_phrasebank.md` | **跨境结算 & 金融经济学 SSCI 论文母语骨架句型库**（对标 *FRL* / *Economics Letters* / *JEP* / *BIS*） |

---

## 电脑 ↔ iPhone 全场景云端同步配置（一次性 3 分钟搞定）

系统已升级为 **Windows 桌面端 + iOS 离线 PWA + GitHub 私有 Gist 时间戳防冲突合并** 架构：即使电脑关机，你在图书馆或通勤路上用 iPhone 5G（甚至地铁无网离线）刷闪卡、勾选《1984》章节、新增词句，回到电脑打开桌面图标后两边都会**逐条按最新时间戳自动合并，绝不互相覆盖**。

### 第一步：把手机端 PWA 免费托管到 GitHub Pages
1. 在你的 GitHub 新建一个仓库（例如命名为 `english-mastery-os`，设为 **Public** 即可免费用 GitHub Pages；放心，你的私人进度和密钥已被 `.gitignore` 严格隔离，绝不会进入代码仓）。
2. 在本项目目录运行一键推送脚本（或直接告诉我你的仓库地址让我帮你推）：
   ```powershell
   .\deploy_to_github.ps1 -RepoUrl "https://github.com/<你的GitHub用户名>/english-mastery-os.git"
   ```
3. 在 GitHub 仓库网页点 **Settings → Pages** → `Branch` 选择 **`main`** + **`/ (root)`** → 点击 **Save**。约 1 分钟后即可获得你的手机专属应用网址：`https://<你的用户名>.github.io/english-mastery-os/`。

### 第二步：在电脑桌面应用中一键初始化“私有云同步仓”
1. 双击电脑桌面的 **`English Mastery OS`** 图标 → 点击右上角 **`☁️ 连接云同步`**；
2. 点击弹窗内的链接（已自动帮你预勾选唯一的 `gist` 权限），生成一个 GitHub Token（`ghp_...`）粘贴进去 → 点击 **`🚀 一键创建/连接私有同步仓`**；
3. 点击弹窗中的 **`📱 从本机复制一键配对码`**（获得一串 `EMOS1:...` 口令）。

### 第三步：在 iPhone / iPad 上安装全屏桌面 App 并 3 秒配对
1. 用 iPhone 自带的 **Safari 浏览器** 打开你的 `https://<你的用户名>.github.io/english-mastery-os/`；
2. **关键一步**：先点击 Safari 底部中间的 **「分享按钮 ⬆️」→「添加到主屏幕 (Add to Home Screen)」**（手机桌面会出现与电脑同款的专属高清无黑边图标 **`English OS`**）；
3. 从 iPhone 桌面点开 **`English OS`** 全屏应用 → 点右上角 **`☁️ 连接云同步`** → 粘贴刚才复制的 `EMOS1:...` 配对码 → 点 **`⚡ 配对同步`**，双端彻底打通！

---

## 3 分钟日常上手

### 1. 打开交互式训练工作台
* **方式 A（最快，零依赖）**：直接在资源管理器中双击打开 `workbench.html`（学习记录自动保存在浏览器本地存储中）。
* **方式 B（推荐，本地服务模式）**：在当前目录终端运行：
  ```powershell
  python start.py
  ```
  系统将自动在浏览器打开 `http://127.0.0.1:8765`，并将学习进度实时同步到本地 `data/user_state.json`。

### 2. 三步把首批 55 张母语级英英挖空卡导入 Anki
1. 打开 **Anki** 桌面端 → 点击底部 **「导入文件 (Import File)」**；
2. 选择 `anki/cfa_gre_1984_cloze_deck.tsv`；
3. 确认笔记类型为 **Cloze（填空题）**、勾选 **允许在字段中使用 HTML** → 点击导入即可直接开刷！

### 3. 开启《1984》第一章心流阅读
1. 阅读前先花 3 分钟扫一眼 `reading_1984/part1_companion_guide.md` 中 **Chapter 1 的 8 个章前扫障词**（建立印象即可，不死背）；
2. 打开你的《1984》英文原版电子书（推荐 Kindle / Apple Books / Readwise 绑定朗文英英词典 LDOCE），**一口气读完 Chapter 1（每页查词不超过 3 次）**；
3. 合上书，在 `workbench.html` 的 **「90秒费曼口语工坊」** 录一段 90 秒英文复述，一键复制 AI 重构指令发到对话中批改升级！
