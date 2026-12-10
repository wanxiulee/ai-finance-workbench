/* =========================================================================
 * AI 硬科技财经情报工作台 · 最新情报包
 * 由阶段二闭环流程生成（采集 raw_digest.txt → 多空辩论审计 → 写入本文件）
 * 班次名：08:50 盘前定调；实际采集 2026-12-10 09:20:08，处于集合竞价撮合阶段（09:15-09:25）
 *         A股指数涨跌/成交额显示 0.00%/0万 是因为指数尚未开盘计算；
 *         个股涨跌幅为竞价虚拟撮合参考价，9:25 前可随撤单变化，不是最终开盘价、更不是全天量能。
 *         美股为隔夜 12/9 美国交易日收盘；快讯为 12/10 当日 08:57-09:17 电报。
 * 数据来源：腾讯行情(48) / 财联社电报(20) / 新浪7x24(50) / 东财7x24(0) / 海外RSS(16)
 * 口径：全部数据来自 raw_digest.txt，未出现的数据一律不编造（本包不含任何 A 股成交额数据）。
 * 合规：688 标的仅作产业风向标，交易敞口一律映射 ETF 或观察池非 688 龙头。
 * 免责声明：本文件为研究记录，不构成任何个股买入建议。
 * ========================================================================= */

window.__LATEST_INTEL__ = {
  "dateStr": "2026-12-10",
  "dateLabel": "2026-12-10 08:50 盘前定调 (DeepSeek-V4.1-Flash)",
  "generatedAt": "2026-12-10T09:20:57+08:00",
  "isLiveAi": true,

  "pulse": [
    {
      "style": "macro",
      "eyebrow": "🟣 隔夜外围·拆细分：硬件暴涨对撞软件杀估值",
      "title": "MU +11.11%（363.13 亿美元天量）领涨，AMD +4.51% / LITE +4.56% / COHR +4.45% / CRWV +4.61%；MSFT -3.98%、ASML -1.53%、GOOGL -0.71% 反向",
      "desc": "隔夜 12/9 是「买硬件、杀软件」，不是笼统的美股大涨：涨的是存储（MU 739.08）、光器件（LITE/COHR）、算力（NVDA +2.28%、AMD）、电源（VRT +3.46%），跌的是软件（MSFT）、光刻（ASML）、搜索（GOOGL）。博通 AVGO 仅 +1.39%，远弱于 MU，说明市场对盘后 XPU 指引的反应克制。A股 09:20 竞价参考价：515880 报 0.409(+1.24%)、588170 报 0.819(+0.74%)、301165 报 85.08(+2.43%)、300394 +2.05%、301308 +1.89%。"
    },
    {
      "style": "policy",
      "eyebrow": "🔵 国内硬变量·优先于外围：财联社 09:08 博通 XPU 指引",
      "title": "博通CEO陈福阳：2027财年为四家前沿模型客户交付四款不同 XPU 大规模量产版本；09:17 盘中宝称先进工艺需求同比增超40%",
      "desc": "按「卖方/产业指引 → 政策 → 被动资金 → 外围」的顺序，今日最先看的是 09:08/09:17 的国内硬变量，而不是隔夜美光。XPU 量产指向定制 ASIC、交换互联、先进封装链条；ServeTheHome 同日 RSS 有 Marvell 自研有源电缆（AEC）作为旁证。但注意这是 2027 财年远期指引，AVGO 正股隔夜只涨 1.39%，不构成今日追高授权。"
    },
    {
      "style": "risk",
      "eyebrow": "🔴 风控哨兵·祖训一二三",
      "title": "竞价一致高开 = 追高即接货；拓维 32.01 竞价 -5.30% 先辨错杀，别急着抄",
      "desc": "祖训一：隔夜硬件暴涨 + 财联社 AI 利好 + 竞价普涨 = 预期高度一致，持仓活跃仓高抛做T降本，狙击池 SZ301165 严禁竞价追高。祖训二：开盘后放量冲不破前高即减。祖训三：拓维竞价独跌与早盘急跌都不慌割，但必须区分情绪错杀与逻辑破坏；尾盘无消息急拉按诱多处理。口径提醒：09:20 竞价参考价在 9:25 前可变，所有动作以 9:25 最终开盘与开盘后量能为准。"
    }
  ],

  "intelList": [
    {
      "id": "N1",
      "priority": "P0",
      "grade": "A",
      "discType": "WARN",
      "discTag": "⚠️ 祖训一预警：隔夜硬件暴涨 + 09:08 博通 XPU 利好 + 09:17 财联社盘中宝，竞价一致高开是出货窗口不是买点",
      "title": "博通 2027 财年四款 XPU 大规模量产指引落地，叠加隔夜 MU +11.11% 与财联社 AI 需求利好，A股光模块/存储竞价普涨——预期一致，高开就跑",
      "fact": "财联社 12/10 09:08:09 电报：博通总裁兼 CEO 陈福阳在财报会表示 XPU 需求持续加速，2027 财年预计为四家前沿模型客户交付四款不同 XPU 大规模量产版本。09:17:12【盘中宝】：同比增超40%，AI 驱动全球支出持续快速增长，这家企业产品已应用于先进工艺领域。隔夜美股 MU +11.11%、AMD +4.51%、LITE +4.56%、COHR +4.45%。09:20 竞价参考价：301165 报 85.08(+2.43%)、300394 报 140.00(+2.05%)、301308 报 203.60(+1.89%)、301666 报 300.88(+1.99%)、300475 报 104.00(+1.58%)、515880 报 0.409(+1.24%)，指数与成交额仍为 0（竞价未开盘计算）。",
      "mapping": "交易敞口只用 ETF【通信ETF国泰 515880】【科创半导体ETF华夏 588170】【半导体设备ETF国泰 159516】表达；XPU/先进工艺链的非 688 观察池为【中际旭创 300308】【天孚通信 300394】【工业富联 601138】【深南电路 002916】；688 标的（688981/688041/688256/688825）仅作风向标，不给买入建议；狙击池【锐捷网络 301165】只观察不追高。",
      "action": "①祖训一：竞价一致高开，持仓活跃仓优先高抛做T降本，不新增追高仓；②SZ301165 竞价 +2.43% 严禁竞价追，等 9:25 开盘后 15-30 分钟量价确认；③祖训二：高开冲不破前高且放量滞涨立即减；④祖训三：尾盘无消息急拉按诱多减仓不过夜；⑤本条为盘前定调，所有动作以 9:25 最终开盘为准，09:20 参考价可因撤单变化。",
      "counterView": "反方挑刺：博通 XPU 是改变分子端假设的硬变量（远期需求上修），且 MU 363 亿美元天量真金白银、LITE/COHR 同步大涨，若今日只是温和小幅高开并放量站稳，机械执行「高开就跑」会踏空主线。另一个证伪点是竞价参考价在 9:25 前可撤单，+2.43% 未必是最终开盘。正式证伪条件：若 301165/300394 开盘后放量突破竞价高并守住，一致杀未发生，本条预警要认错；若高开低走、三剑客放量滞涨，则祖训一完全成立。",
      "mappedCodes": ["SH515880", "SH588170", "SZ159516", "SZ301165", "SZ300394", "SZ300308"],
      "sourceLabel": "财联社 12/10 09:08:09、09:17:12 电报 + 隔夜美股 12/9 收盘 + 09:20 竞价参考价（raw_digest.txt）",
      "url": ""
    },
    {
      "id": "N2",
      "priority": "P0",
      "grade": "A",
      "discType": "DIVERGE",
      "discTag": "🔀 结构分化：买硬件、杀软件——不能用「美股大涨」外推到 A股 AI 应用与设备全链条",
      "title": "隔夜 MU +11.11% 对撞 MSFT -3.98%：存储/光器件/算力普涨，而软件、光刻、搜索收跌，AVGO 仅 +1.39% 说明利好被克制定价",
      "fact": "raw_digest.txt 隔夜收盘：MU 739.08(+11.11%，36313215638 美元)、AMD 437.85(+4.51%)、CRWV 46.94(+4.61%)、LITE 582.62(+4.56%)、COHR 240.76(+4.45%)、VRT 185.03(+3.46%)、NVDA 132.82(+2.28%)、AVGO 316.37(+1.39%)、TSM 341.43(+1.12%)、ANET 195.00(+0.71%)；下跌 MSFT 457.89(-3.98%，12344654015 美元)、ASML 1309.24(-1.53%)、GOOGL 282.54(-0.71%)。同一时段 A股 09:20 竞价：300308 仅 +0.24%、601869 长飞光纤 0.00%、300115 +0.04%、002230 +0.11%，与 301165/300394 的 +2% 以上并不同步。",
      "mapping": "强势细分映射到【存储：301308 江波龙、301666 大普微-UW、300475 香农芯创】【光器件：300394 天孚通信、300502 新易盛、300308 中际旭创】【电源散热：002837 英维克、300870 欧陆通】；弱势侧提示 AI 应用【002230 科大讯飞】与机器人【562500 机器人ETF华夏】不宜跟随外推。交易敞口仍优先 ETF，688 标的只作风向标。",
      "action": "①按细分而非总指数决策：只承认隔夜硬件链的映射，不把「美股大涨」当成 A股全科技利好；②若硬件链高开后龙头 300308 与长飞 601869 仍不跟，按祖训一减仓而非加仓；③应用/机器人端不因海外上涨补仓，等自身放量；④祖训二：细分内部出现放量滞涨的个股先减。",
      "counterView": "反方挑刺：MSFT -3.98% 可能是个股财报/云指引问题，不等于 AI 资本开支见顶；若今日 A股硬件链小幅高开后由 300308 龙头放量接力，则「分化」只是隔夜一次性错价，A股会自行修复。另一个反向逻辑：ASML -1.53% 若代表设备端被杀，A股半导体设备 ETF 159516 的 +1.04% 竞价可能难以维持。证伪点：观察 300308 与 601869 开盘后能否由平开转为放量上攻；若不能，分化判断成立。",
      "mappedCodes": ["SZ300308", "SZ300502", "SZ300394", "SZ301308", "SZ002230", "SH562500", "SH515880"],
      "sourceLabel": "raw_digest.txt 隔夜美股 12/9 收盘 + 09:20 A股竞价参考价",
      "url": ""
    },
    {
      "id": "N3",
      "priority": "P0",
      "grade": "B",
      "discType": "FLOW",
      "discTag": "💰 被动资金口径修正：股票型 ETF 两融减少、债券型增加，科创50 份额内部大分化——是「托」不是「拉」",
      "title": "ETF 两融总额 1254.59 亿仅增 5.42 亿，但股票型减 9.79 亿、债券型增 15.54 亿；科创50 宽基易方达 +44.25 亿份对华夏 -12.45 亿份",
      "fact": "财联社 12/10 09:13:59：截至 12月9日，ETF 两市融资融券余额 1254.59 亿元，较上个交易日增加 5.42 亿元；其中股票型 ETF 两融余额 716.11 亿元，减少 9.79 亿元；债券型 ETF 两融余额 63.31 亿元，增加 15.54 亿元。09:14:13：12月9日股票型 ETF 份额增加前三为易方达上证科创板50ETF +44.25 亿份、嘉实中证500ETF +16.08 亿份、广发创业板ETF +13.11 亿份；减少前三含华夏上证科创板50成份ETF -12.45 亿份。09:20 竞价：588170 报 0.819(+0.74%)、159516 报 0.585(+1.04%)，指数与成交额为 0。",
      "mapping": "被动观察敞口：【科创半导体ETF华夏 588170】【半导体设备ETF国泰 159516】【机器人ETF华夏 562500】。重要口径：财联社数据是科创50宽基 ETF 的份额变化，与 588170 这只科创半导体主题 ETF 不是同一产品，不能把 +44.25 亿份直接算到 588170 头上；688 标的仅作风向标。",
      "action": "①被动资金份额增加只当「托」不当「拉」，不因份额数据追高个股或 ETF；②588170/159516 竞价小幅高开，持有观察，等开盘后量能确认再决定；③股票型两融 -9.79 亿说明杠杆在撤，若开盘冲高不破前高按祖训二减；④不把债券型两融增加解读为科技风险偏好回升。",
      "counterView": "反方挑刺：宽基份额 +44.25 亿份是实打实的增量申购，若今日科技继续走强，把它说成「托不是拉」可能低估被动资金的持续买盘；份额流出 -12.45 亿份也可能只是同一批资金在易方达与华夏产品间做费率/流动性切换，而非撤离科创。证伪点：若 588170 开盘后放量走高并守住 0.819 竞价参考价之上，则被动资金是主动推升；若快速回落，则「托底不托价」成立。",
      "mappedCodes": ["SH588170", "SZ159516", "SH562500"],
      "sourceLabel": "财联社 12/10 09:13:59、09:14:13 电报（raw_digest.txt）",
      "url": ""
    },
    {
      "id": "N4",
      "priority": "P1",
      "grade": "B",
      "discType": "RISK",
      "discTag": "⛔ 祖训三：早盘急跌不慌割，但必须辨错杀与逻辑破坏——拓维竞价 -5.30% 不抄底",
      "title": "拓维信息 32.01 竞价 -5.30%，是全场唯一显著下跌的 A股标的，与硬件链普涨背离；无对应个股利空出现在本次采集",
      "fact": "raw_digest.txt 09:20 竞价参考价：sz002261 拓维信息 32.01(-5.30%)，而同期 301165 +2.43%、300394 +2.05%、301308 +1.89%、588170 +0.74%。本次采集的财联社 Top5 电报中没有拓维对应的个股利空。注意 09:20 属集合竞价撮合阶段，个股涨跌幅为虚拟撮合参考价，9:25 前可因撤单变化，成交额均为 0 万，无法判断是否放量。",
      "mapping": "仅作情绪温度计，不向同链条外推；不把拓维的弱势映射到【锐捷网络 301165】或【星网锐捷 002396】。交易敞口仍以 ETF【通信ETF国泰 515880】【科创半导体ETF华夏 588170】表达。",
      "action": "①祖训三：持仓者不在竞价与早盘急跌中慌割，先看开盘后 30 分钟量价；②但 -5.30% 若开盘后放量跌破前低且无消息修复，按逻辑破坏处理、减仓而不是死扛；③不抄底、不补仓；④尾盘若出现无消息急拉，按诱多减仓。",
      "counterView": "反方挑刺：竞价 -5.30% 很可能是大额虚假挂单或隔夜持仓恐慌单，9:25 前撤单后完全可能平开甚至翻红；若开盘快速收复，按祖训三死守反而是对的。反向逻辑：若这是连续多日的资金撤离（前期人气票逻辑破坏），则「错杀」是自我安慰，越早减越好。证伪点：开盘 30 分钟能否收复 32.01 竞价参考价且缩量；不能收复且放量则逻辑破坏成立。",
      "mappedCodes": ["SZ002261", "SH515880", "SH588170"],
      "sourceLabel": "raw_digest.txt 09:20 竞价参考价 + 财联社 Top5 电报（无对应个股利空）",
      "url": ""
    },
    {
      "id": "N5",
      "priority": "P1",
      "grade": "B",
      "discType": "WARN",
      "discTag": "⚠️ 狙击池纪律：301165 竞价 +2.43% 领涨但龙头 300308 只 +0.24%、长飞 0.00%——跟风票抢跑，禁追",
      "title": "光模块/光纤链竞价内部严重分化：301165 +2.43%、300394 +2.05% 抢跑，300308 +0.24%、601869 0.00%、600487 +1.71% 未同步",
      "fact": "raw_digest.txt 09:20 竞价参考价：sz301165 锐捷网络 85.08(+2.43%)、sz300394 天孚通信 140.00(+2.05%)、sz300502 新易盛 180.11(+1.53%)、sz300308 中际旭创 405.50(+0.24%)、sh601869 长飞光纤 251.91(0.00%)、sh600487 亨通光电 39.36(+1.71%)、sz002396 星网锐捷 25.60(+0.71%)、sh562500 机器人ETF华夏 0.858(+0.23%)。所有 A股成交额为 0 万，竞价阶段不能判断是否放量。",
      "mapping": "狙击池【锐捷网络 301165】只观察不追高；链主观察【中际旭创 300308】【天孚通信 300394】【新易盛 300502】，光纤侧【长飞光纤 601869】【亨通光电 600487】；交易敞口优先【通信ETF国泰 515880】。688 标的仅作风向标，不给买入建议。",
      "action": "①祖训一：301165 竞价 +2.43% 严禁竞价追高，等龙头 300308 确认方向；②若开盘后龙头不跟而跟风票冲高回落，按祖训二减；③通信ETF 515880 竞价 0.409(+1.24%)，持仓者按祖训一高抛做T降本，不在竞价加仓；④尾盘无消息急拉按诱多处理。",
      "counterView": "反方挑刺：龙头 300308 平开而二线抢跑，也可能是二线有个股订单预期、龙头已进入高位横盘，不能一概认定跟风抢跑；竞价阶段成交额为 0，+2.43% 的可靠性本身有限。证伪点：若开盘后 300308 放量上攻且 301165 回踩不破竞价价，则二线抢跑变主线共振，禁追过严需修正。",
      "mappedCodes": ["SZ301165", "SZ300308", "SZ300394", "SZ300502", "SH601869", "SH600487", "SH515880"],
      "sourceLabel": "raw_digest.txt 09:20 A股竞价参考价",
      "url": ""
    },
    {
      "id": "N6",
      "priority": "P1",
      "grade": "C",
      "discType": "RADAR",
      "discTag": "📡 688 只作产业风向标：多数翻红但弱于非 688 链主，中芯/寒武纪零涨幅——不给直接买入建议",
      "title": "科创板风向标竞价温和：长鑫科技 +1.47%、宇树科技-W +1.27%、海光信息 +0.85%、华丰科技 +0.60%，中芯国际 +0.01%、寒武纪 0.00%",
      "fact": "raw_digest.txt 09:20 竞价参考价：sh688825 长鑫科技 41.50(+1.47%)、sh688836 宇树科技-W 725.40(+1.27%)、sh688041 海光信息 218.00(+0.85%)、sh688629 华丰科技 139.99(+0.60%)、sh688981 中芯国际 130.51(+0.01%)、sh688256 寒武纪 1033.99(0.00%)；同期非 688 的 301165 +2.43%、300394 +2.05%。A股指数仍为 0.00%/0万，说明指数与量能尚未计算。",
      "mapping": "688 标的仅作产业温度计，不输出任何直接买入建议；风险敞口映射至【科创半导体ETF华夏 588170】【机器人ETF华夏 562500】或观察池非 688 龙头【中际旭创 300308】【天孚通信 300394】【锐捷网络 301165（只观察）】。",
      "action": "①把 688 的涨幅排序当风向标：设备/存储强于算力核心资产；②若中芯、寒武纪持续零涨幅，科创板核心资产未跟，588170 反弹只按情绪修复处理；③不因 688 个股涨幅直接买入 688 标的，用 ETF 表达；④祖训二：科创链放量滞涨即减。",
      "counterView": "反方挑刺：科创板 20cm 弹性尚未在竞价释放，中芯/寒武纪零涨幅可能只是大市值票竞价不活跃，午后完全可能补涨；用竞价参考价判断「688 弱于非 688」样本太薄。另一个反向逻辑：若 688 风向标午后走强，588170 的 +0.74% 竞价就是低估。证伪点：开盘后 688825/688041 能否放量走强并带动 588170 站上 0.819 参考价；不能则风向标转弱成立。",
      "mappedCodes": ["SH588170", "SH562500"],
      "sourceLabel": "raw_digest.txt 09:20 竞价参考价（688 标的仅作风向标）",
      "url": ""
    },
    {
      "id": "N7",
      "priority": "P1",
      "grade": "C",
      "discType": "MEDIUM",
      "discTag": "🌐 海外一手存档：SC26 存储网络、Marvell AEC、Perplexity on NVIDIA——中期线索，不作今日买卖依据",
      "title": "16 条海外 RSS 一手线索：Google Cloud Managed Lustre 10TBps C4NX（SC26）、Marvell 自研有源电缆、NVIDIA 开放模型与 Perplexity 加速计算",
      "fact": "raw_digest.txt 海外 RSS 16 条，含 ServeTheHome《Google Cloud Managed Lustre 10TBps C4NX Node on Display at SC26》《Marvell is Now Selling Its Own Active Electrical Cables》《MSI EdgeXpert MS-C931 Review: MSI’s Expert Take on GB10》；NVIDIA Blog《Perplexity Computer Runs on NVIDIA Accelerated Computing》《NVIDIA Open Models Invite Researchers to Break Ground Across Fields》；Google AI Blog《Create and edit images in Search with Nano Banana 3》；OpenAI《How Mazda and OpenAI are rethinking automotive design with Astra》。",
      "mapping": "中期产业线索：AEC/高速互联映射【长飞光纤 601869】【亨通光电 600487】（竞价 0.00%/+1.71%），SC26 存储网络与算力租赁映射【润泽科技 300442】【工业富联 601138】；AI 应用侧线索不做今日交易依据。全部交易敞口仍以 ETF 表达，688 标的仅作风向标。",
      "action": "①仅存档与跟踪，不用厂商博客直接触发今日买卖；②若长飞 601869 开盘后由平开转放量，再考虑 AEC 映射；③应用侧（002230 科大讯飞竞价 +0.11%）未同步，不做高低切换；④祖训三：尾盘因海外叙事偷袭拉升按诱多处理。",
      "counterView": "反方挑刺：厂商博客多为自述，不含订单金额与交付时点，把它作为产业线索可以，作为交易催化很弱；且长飞竞价 0.00% 说明 AEC 映射当日并未成立。反向机会是：若硬件链高开低走，资金可能切向低位的 AI 应用与机器人，届时应用侧滞涨反而是补涨起点。证伪点：长飞/亨通开盘后是否放量、562500 机器人ETF华夏是否站上关键位。",
      "mappedCodes": ["SH601869", "SH600487", "SZ300442", "SH601138", "SH562500"],
      "sourceLabel": "海外 RSS 原文（NVIDIA Blog / Google AI Blog / OpenAI News / ServeTheHome）",
      "url": "https://www.servethehome.com/google-cloud-managed-lustre-10tbps-c4nx-node-on-display-at-sc26/"
    }
  ],

  "appendixLinks": [
    { "title": "[NVIDIA Blog] Perplexity Computer Runs on NVIDIA Accelerated Computing, Speeding Productivity at NVIDIA", "source": "NVIDIA Blog", "url": "https://blogs.nvidia.com/blog/perplexity-computer-accelerated-computing-productivity/" },
    { "title": "[NVIDIA Blog] American Manufacturing Needs You, NVIDIA’s Suppliers Say", "source": "NVIDIA Blog", "url": "https://blogs.nvidia.com/blog/reindustrializing-america-advanced-semiconductors-supply-chains/" },
    { "title": "[NVIDIA Blog] NVIDIA Open Models Invite Researchers to Break Ground Across Fields", "source": "NVIDIA Blog", "url": "https://blogs.nvidia.com/blog/neurips-open-models-research/" },
    { "title": "[NVIDIA Blog] NVIDIA’s Gilad Shainer: The Network Connects Racks of Servers Into ‘One Computer’", "source": "NVIDIA Blog", "url": "https://blogs.nvidia.com/blog/gtc-washington-dc-gilad-shainer/" },
    { "title": "[Google AI Blog] Try your Google AI Ultra plan in eligible coding agents", "source": "Google AI Blog", "url": "https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/" },
    { "title": "[Google AI Blog] We’re co-designing an AI research assistant for policymakers.", "source": "Google AI Blog", "url": "https://blog.google/innovation-and-ai/models-and-research/google-research/policy-compass-south-africa-ai-research/" },
    { "title": "[Google AI Blog] Create and edit images in Search with Nano Banana 3, our best image model yet.", "source": "Google AI Blog", "url": "https://blog.google/products-and-platforms/products/search/nano-banana-3-search/" },
    { "title": "[Google AI Blog] See what worked in 2026 before you plan 2027, with Ask Advisor in Google Analytics.", "source": "Google AI Blog", "url": "https://blog.google/products/marketingplatform/analytics/end-of-year-analytics/" },
    { "title": "[OpenAI News] OpenAI and Moonshot partner to introduce earlier interventions to help prevent violence-related harm", "source": "OpenAI News", "url": "https://openai.com/index/violence-interventions-in-chatgpt" },
    { "title": "[OpenAI News] How Mazda and OpenAI are rethinking automotive design with Astra", "source": "OpenAI News", "url": "https://openai.com/index/mazda-openai-automotive-design-astra" },
    { "title": "[OpenAI News] How much water and electricity does AI use?", "source": "OpenAI News", "url": "https://openai.com/index/how-much-water-and-electricity-does-ai-use" },
    { "title": "[OpenAI News] Scaling a coordinated response to critical vulnerabilities", "source": "OpenAI News", "url": "https://openai.com/index/vulnerability-response-with-ai" },
    { "title": "[ServeTheHome] Dell XPS 16 Creator Edition Review: NVIDIA Adds a Spark to Dell’s Prosumer Laptop", "source": "ServeTheHome", "url": "https://www.servethehome.com/dell-xps-16-creator-edition-laptop-review/" },
    { "title": "[ServeTheHome] Marvell is Now Selling Its Own Active Electrical Cables", "source": "ServeTheHome", "url": "https://www.servethehome.com/marvell-is-now-selling-its-own-active-electrical-cables/" },
    { "title": "[ServeTheHome] MSI EdgeXpert MS-C931 Review: MSI’s Expert Take on GB10", "source": "ServeTheHome", "url": "https://www.servethehome.com/msi-edgexpert-ms-c931-review-msis-expert-take-on-gb10/" },
    { "title": "[ServeTheHome] Google Cloud Managed Lustre 10TBps C4NX Node on Display at SC26", "source": "ServeTheHome", "url": "https://www.servethehome.com/google-cloud-managed-lustre-10tbps-c4nx-node-on-display-at-sc26/" }
  ]
};
