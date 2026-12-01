#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI硬科技财经情报工作台 · 方案 C 云端 4 班车采集与多空辩论审计引擎
=========================================================================
运行节奏（北京时间，周一至周五由 GitHub Actions 自动触发）：
  1. 08:50 盘前定调     —— 汇总隔夜美股4链+国内政策，赶在 9:15 集合竞价前预警高开风险
  2. 11:50 午休复盘     —— 汇总半日6大赛道轮动与成交放量，评估午后回踩低吸点
  3. 14:25 尾盘主力预警 —— 紧盯 14:30 主力异动，专防“尾盘急拉非奸即盗”（祖训三）
  4. 15:30 盘后深度复盘 —— 全天收盘、两融/成交额与盘后重磅公告归因，规划次日策略

核心优势：
  - 数据层全部由确定性开源接口免费采集（腾讯财经实时44股 + 财联社7x24电报 + AkShare资金/两融 + 海外硬科技RSS）
  - 模型层只做纯文本高阶推理与多空辩论审计（不调用 Google Search 联网工具），天然绕开 Free 免费层 429 联网配额限制！
  - 严格隐私保护：本脚本绝不写入、绝不输出用户个人实盘份额与持仓成本。
"""

import json
import os
import re
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional, Tuple

import requests

# 尝试导入 akshare，若运行环境缺失则优雅降级不崩溃
try:
    import akshare as ak
except ImportError:
    ak = None

# =============================================================================
# 1. 全局配置与 44 只核心标的清单
# =============================================================================
BJT = timezone(timedelta(hours=8))
HTTP_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
    )
}

TRACKED_TICKERS: List[Dict[str, Any]] = [
    # Tier 1: 实战关注焦点 (3)
    {"tier": 1, "code": "SH515880", "qt": "sh515880", "name": "通信ETF国泰", "sector": "OPTICS", "can_trade": True, "role": "核心关注ETF(通信/光模块)"},
    {"tier": 1, "code": "SH588170", "qt": "sh588170", "name": "科创半导体ETF", "sector": "OSAT", "can_trade": True, "role": "核心关注ETF(国产半导体)"},
    {"tier": 1, "code": "SZ301165", "qt": "sz301165", "name": "锐捷网络", "sector": "OPTICS", "can_trade": True, "role": "重点狙击股(AI交换机)"},
    # Tier 2: 6大赛道可交易观察股 (21)
    {"tier": 2, "code": "SZ300308", "qt": "sz300308", "name": "中际旭创", "sector": "OPTICS", "can_trade": True},
    {"tier": 2, "code": "SZ300502", "qt": "sz300502", "name": "新易盛", "sector": "OPTICS", "can_trade": True},
    {"tier": 2, "code": "SZ300394", "qt": "sz300394", "name": "天孚通信", "sector": "OPTICS", "can_trade": True},
    {"tier": 2, "code": "SH601869", "qt": "sh601869", "name": "长飞光纤", "sector": "OPTICS", "can_trade": True},
    {"tier": 2, "code": "SH600487", "qt": "sh600487", "name": "亨通光电", "sector": "OPTICS", "can_trade": True},
    {"tier": 2, "code": "SZ002396", "qt": "sz002396", "name": "星网锐捷", "sector": "OPTICS", "can_trade": True},
    {"tier": 2, "code": "SZ301308", "qt": "sz301308", "name": "江波龙", "sector": "MEMORY", "can_trade": True},
    {"tier": 2, "code": "SZ301666", "qt": "sz301666", "name": "大普微-UW", "sector": "MEMORY", "can_trade": True},
    {"tier": 2, "code": "SZ300475", "qt": "sz300475", "name": "香农芯创", "sector": "MEMORY", "can_trade": True},
    {"tier": 2, "code": "SH600584", "qt": "sh600584", "name": "长电科技", "sector": "OSAT", "can_trade": True},
    {"tier": 2, "code": "SZ002156", "qt": "sz002156", "name": "通富微电", "sector": "OSAT", "can_trade": True},
    {"tier": 2, "code": "SZ301660", "qt": "sz301660", "name": "粤芯半导体-U", "sector": "OSAT", "can_trade": True},
    {"tier": 2, "code": "SZ159516", "qt": "sz159516", "name": "半导体设备ETF", "sector": "OSAT", "can_trade": True},
    {"tier": 2, "code": "SZ002837", "qt": "sz002837", "name": "英维克", "sector": "POWER", "can_trade": True},
    {"tier": 2, "code": "SZ300870", "qt": "sz300870", "name": "欧陆通", "sector": "POWER", "can_trade": True},
    {"tier": 2, "code": "SZ300442", "qt": "sz300442", "name": "润泽科技", "sector": "POWER", "can_trade": True},
    {"tier": 2, "code": "SH601138", "qt": "sh601138", "name": "工业富联", "sector": "PCB", "can_trade": True},
    {"tier": 2, "code": "SZ002916", "qt": "sz002916", "name": "深南电路", "sector": "PCB", "can_trade": True},
    {"tier": 2, "code": "SH562500", "qt": "sh562500", "name": "机器人ETF", "sector": "ROBOT", "can_trade": True},
    {"tier": 2, "code": "SZ300115", "qt": "sz300115", "name": "长盈精密", "sector": "ROBOT", "can_trade": True},
    {"tier": 2, "code": "SZ002230", "qt": "sz002230", "name": "科大讯飞", "sector": "ROBOT", "can_trade": True},
    # Tier 3: 7只A股产业风向标（688仅作风向标，不输出直接买入建议）
    {"tier": 3, "code": "SH688981", "qt": "sh688981", "name": "中芯国际", "sector": "CN_WIND", "can_trade": False},
    {"tier": 3, "code": "SH688256", "qt": "sh688256", "name": "寒武纪", "sector": "CN_WIND", "can_trade": False},
    {"tier": 3, "code": "SH688041", "qt": "sh688041", "name": "海光信息", "sector": "CN_WIND", "can_trade": False},
    {"tier": 3, "code": "SH688629", "qt": "sh688629", "name": "华丰科技", "sector": "CN_WIND", "can_trade": False},
    {"tier": 3, "code": "SZ002261", "qt": "sz002261", "name": "拓维信息", "sector": "CN_WIND", "can_trade": True},
    {"tier": 3, "code": "SH688825", "qt": "sh688825", "name": "长鑫科技", "sector": "CN_WIND", "can_trade": False},
    {"tier": 3, "code": "SH688836", "qt": "sh688836", "name": "宇树科技-W", "sector": "CN_WIND", "can_trade": False},
    # Tier 3: 13只海外美股4链锚点
    {"tier": 3, "code": "NVDA", "qt": "usNVDA", "name": "英伟达", "sector": "US_C1", "can_trade": False},
    {"tier": 3, "code": "AVGO", "qt": "usAVGO", "name": "博通", "sector": "US_C1", "can_trade": False},
    {"tier": 3, "code": "AMD", "qt": "usAMD", "name": "AMD", "sector": "US_C1", "can_trade": False},
    {"tier": 3, "code": "TSM", "qt": "usTSM", "name": "台积电", "sector": "US_C1", "can_trade": False},
    {"tier": 3, "code": "ASML", "qt": "usASML", "name": "阿斯麦", "sector": "US_C1", "can_trade": False},
    {"tier": 3, "code": "LITE", "qt": "usLITE", "name": "Lumentum(老馒头)", "sector": "US_C2", "can_trade": False},
    {"tier": 3, "code": "COHR", "qt": "usCOHR", "name": "Coherent", "sector": "US_C2", "can_trade": False},
    {"tier": 3, "code": "ANET", "qt": "usANET", "name": "Arista", "sector": "US_C2", "can_trade": False},
    {"tier": 3, "code": "GOOGL", "qt": "usGOOGL", "name": "Google", "sector": "US_C3", "can_trade": False},
    {"tier": 3, "code": "MSFT", "qt": "usMSFT", "name": "微软", "sector": "US_C3", "can_trade": False},
    {"tier": 3, "code": "CRWV", "qt": "usCRWV", "name": "CoreWeave", "sector": "US_C3", "can_trade": False},
    {"tier": 3, "code": "VRT", "qt": "usVRT", "name": "维谛技术", "sector": "US_C4", "can_trade": False},
    {"tier": 3, "code": "MU", "qt": "usMU", "name": "美光科技", "sector": "US_C4", "can_trade": False},
]

SECTOR_CN_NAMES = {
    "OPTICS": "光通信与算力网络",
    "MEMORY": "存储与HBM",
    "OSAT": "先进封测与晶圆",
    "POWER": "液冷/电源/AIDC",
    "PCB": "服务器与PCB(昇腾)",
    "ROBOT": "机器人与国产模型",
}

AI_MACRO_KEYWORDS = [
    "光刻机", "ASML", "阿斯麦", "台积电", "CoWoS", "HBM", "DRAM", "存储", "封测", "晶圆",
    "中芯国际", "长鑫", "长电科技", "通富微电", "粤芯", "半导体", "国产替代", "大基金", "大普微", "江波龙", "香农芯创",
    "英伟达", "NVIDIA", "NVDA", "黄仁勋", "博通", "Broadcom", "AMD", "苏姿丰", "TPU", "ASIC",
    "昇腾", "华为", "海光", "寒武纪", "平头哥", "超节点", "算力", "智算", "集群", "CoreWeave", "资本开支", "CapEx",
    "液冷", "英维克", "欧陆通", "润泽科技", "工业富联", "深南电路", "PCB", "服务器", "华丰科技", "拓维信息",
    "光模块", "CPO", "NPO", "LPO", "XPO", "OCS", "空芯光纤", "硅光", "交换机", "铜缆", "光通信",
    "中际旭创", "新易盛", "天孚通信", "锐捷网络", "星网锐捷", "长飞光纤", "亨通光电", "Lumentum", "Coherent", "Arista",
    "OpenAI", "GPT", "Gemini", "Neon", "Claude", "Anthropic", "DeepSeek", "xAI", "马斯克", "SpaceX", "星舰",
    "大模型", "AI视频", "世界模型", "李飞飞", "机器人", "宇树", "Optimus", "具身智能", "长盈精密", "科大讯飞",
    "国常会", "证监会", "央行", "发改委", "工信部", "商务部", "平准基金", "国家队", "回购", "两融", "融资余额",
    "ETF", "关税", "出口管制", "BIS", "特朗普", "川普", "美联储", "FOMC", "加息", "降息", "CPI", "PPI", "GDP", "非农",
]

OVERSEAS_RSS_FEEDS = [
    ("NVIDIA Blog", "https://blogs.nvidia.com/feed/"),
    ("Google AI Blog", "https://blog.google/technology/ai/rss/"),
    ("OpenAI News", "https://openai.com/news/rss.xml"),
    ("ServeTheHome (AI Infra)", "https://www.servethehome.com/feed/"),
    ("Tom's Hardware (Semis)", "https://www.tomshardware.com/feeds/all"),
    ("CNBC Tech", "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=19854910"),
]


def detect_slot(now_bjt: datetime) -> Tuple[str, str]:
    """根据当前北京时间或 RUN_SLOT 环境变量确定所属班次及审计侧重点。"""
    override = os.getenv("RUN_SLOT", "").strip()
    slot_map = {
        "premarket": ("08:50 盘前定调", "重点汇总隔夜美股4链与国内政策，赶在 9:15 集合竞价前给出高开兑现风险预警（祖训一）与今日主线映射。"),
        "midday": ("11:50 午休复盘", "重点总结上午 6 大赛道强弱轮动、放量异动标的，评估午后是否出现三波冲高滞涨（祖训二）或分歧低吸窗口。"),
        "tail_alert": ("14:25 尾盘主力预警", "重点聚焦午后 13:00-14:25 资金异动与主力抢筹/跳水苗头，结合祖训三严防 14:30 后尾盘偷袭拉升诱多。"),
        "postmarket": ("15:30 盘后深度复盘", "全面复盘全天行情、两融/成交额水温及盘后最新公告，通过多空辩论规划明日盘前应对预案。"),
    }
    if override in slot_map:
        return slot_map[override]

    hm = now_bjt.hour * 60 + now_bjt.minute
    if hm < 10 * 60 + 30:
        return slot_map["premarket"]
    if hm < 13 * 60 + 30:
        return slot_map["midday"]
    if hm < 15 * 60:
        return slot_map["tail_alert"]
    return slot_map["postmarket"]


def fetch_qt_quotes(qt_codes: List[str]) -> Dict[str, Dict[str, Any]]:
    """通过腾讯财经 qt.gtimg.cn 分批拉取 A 股、指数与美股实时行情。"""
    results: Dict[str, Dict[str, Any]] = {}
    batch_size = 25
    for i in range(0, len(qt_codes), batch_size):
        batch = qt_codes[i:i + batch_size]
        url = f"https://qt.gtimg.cn/q={','.join(batch)}"
        try:
            resp = requests.get(url, headers=HTTP_HEADERS, timeout=10)
            resp.encoding = "gbk"
            for line in resp.text.strip().splitlines():
                m = re.match(r'^v_([^=]+)="([^"]*)";?', line.strip())
                if not m:
                    continue
                qt_code, payload = m.group(1), m.group(2)
                if "~" not in payload:
                    continue
                parts = payload.split("~")
                if len(parts) < 35:
                    continue
                try:
                    price = float(parts[3]) if parts[3] else None
                    change = float(parts[31]) if parts[31] else None
                    pct = float(parts[32]) if parts[32] else None
                    amount_wan = float(parts[37]) if len(parts) > 37 and parts[37] else None
                    ts = parts[30] if len(parts) > 30 else ""
                except ValueError:
                    continue
                if price and price > 0:
                    results[qt_code] = {
                        "name": parts[1],
                        "price": price,
                        "change": change,
                        "pct": pct,
                        "amount_yi": round(amount_wan / 10000.0, 2) if amount_wan else None,
                        "ts": ts,
                    }
        except Exception as exc:
            print(f"[WARN] qt.gtimg.cn batch {i} failed: {exc}")
    return results


def fetch_market_water_temp() -> Dict[str, Any]:
    """获取 A 股大盘指数、两市成交额及沪深两融余额。"""
    water: Dict[str, Any] = {
        "indices": {},
        "total_turnover_yi": None,
        "margin_balance_summary": "未取得最新两融接口数据",
    }
    idx_codes = ["sh000001", "sz399001", "sz399006", "sh000688"]
    idx_quotes = fetch_qt_quotes(idx_codes)
    turnover_sum = 0.0
    for c in idx_codes:
        if c in idx_quotes:
            q = idx_quotes[c]
            water["indices"][q["name"]] = f"{q['price']:.2f} ({q['pct']:+.2f}%)"
            if c in ("sh000001", "sz399001") and q.get("amount_yi"):
                turnover_sum += q["amount_yi"]
    if turnover_sum > 0:
        water["total_turnover_yi"] = round(turnover_sum, 1)

    if ak is not None:
        try:
            sh_df = None
            sz_df = None
            if hasattr(ak, "stock_margin_sse_js"):
                sh_df = ak.stock_margin_sse_js()
            elif hasattr(ak, "macro_china_market_margin_sh"):
                sh_df = ak.macro_china_market_margin_sh()
            if hasattr(ak, "macro_china_market_margin_sz"):
                sz_df = ak.macro_china_market_margin_sz()
            parts = []
            if sh_df is not None and not sh_df.empty:
                last_sh = sh_df.iloc[-1]
                dt = str(last_sh.iloc[0])
                raw_sh = float(last_sh.iloc[1])
                bal_sh = raw_sh / 1e8 if raw_sh > 1e6 else raw_sh
                parts.append(f"沪市融资余额 {bal_sh:.1f}亿({dt})")
            if sz_df is not None and not sz_df.empty:
                last_sz = sz_df.iloc[-1]
                raw_sz = float(last_sz.iloc[1])
                bal_sz = raw_sz / 1e8 if raw_sz > 1e6 else raw_sz
                parts.append(f"深市融资余额 {bal_sz:.1f}亿")
            if parts:
                water["margin_balance_summary"] = "；".join(parts)
        except Exception as exc:
            print(f"[WARN] AkShare margin fetch skipped: {exc}")
    return water


def score_news_relevance(text: str) -> int:
    """根据五层 AI 硬件及宏观政策关键词计算相关度分值。"""
    score = 0
    lower = text.lower()
    for kw in AI_MACRO_KEYWORDS:
        if kw.lower() in lower:
            score += 2
    return score


def fetch_cls_telegraphs(limit: int = 80) -> List[Dict[str, Any]]:
    """抓取财联社 7x24 最新电报（AkShare 主通道 + 新浪 7x24 兜底）。"""
    items: List[Dict[str, Any]] = []
    if ak is not None:
        try:
            df = None
            if hasattr(ak, "stock_news_global_cls"):
                df = ak.stock_news_global_cls(symbol="全部")
            elif hasattr(ak, "stock_info_global_cls"):
                df = ak.stock_info_global_cls(symbol="全部")
            if df is not None and not df.empty:
                for _, row in df.head(limit).iterrows():
                    title = str(row.get("标题", "") or "").strip()
                    content = str(row.get("内容", "") or "").strip()
                    pub_date = str(row.get("发布日期", "") or "").strip()
                    pub_time = str(row.get("发布时间", "") or "").strip()
                    full_text = f"{title} {content}".strip()
                    if not full_text:
                        continue
                    items.append({
                        "source": "财联社电报",
                        "time": f"{pub_date} {pub_time}".strip(),
                        "title": title or content[:42],
                        "content": content[:320],
                        "url": "https://www.cls.cn/telegraph",
                        "score": score_news_relevance(full_text),
                    })
        except Exception as exc:
            print(f"[WARN] AkShare CLS telegraph failed: {exc}")

    if not items:
        try:
            sina_url = "https://zhibo.sina.com.cn/api/zhibo/feed?page=1&page_size=60&zhibo_id=152"
            resp = requests.get(sina_url, headers=HTTP_HEADERS, timeout=10)
            feed_list = resp.json().get("result", {}).get("data", {}).get("feed", {}).get("list", [])
            for row in feed_list:
                txt = re.sub(r"<[^>]+>", "", str(row.get("rich_text", "") or "")).strip()
                if not txt:
                    continue
                items.append({
                    "source": "新浪财经7x24",
                    "time": str(row.get("create_time", "")),
                    "title": txt[:45],
                    "content": txt[:320],
                    "url": str(row.get("docurl") or "https://finance.sina.com.cn/7x24/"),
                    "score": score_news_relevance(txt),
                })
        except Exception as exc:
            print(f"[WARN] Sina 7x24 fallback failed: {exc}")

    relevant = [x for x in items if x["score"] > 0]
    if len(relevant) < 10:
        relevant = items[:20]
    relevant.sort(key=lambda x: x["score"], reverse=True)
    return relevant[:28]


def fetch_overseas_rss() -> List[Dict[str, Any]]:
    """拉取海外一手 AI Infra / 半导体官方博客与科技媒体 RSS。"""
    rss_items: List[Dict[str, Any]] = []
    for source_name, url in OVERSEAS_RSS_FEEDS:
        try:
            resp = requests.get(url, headers=HTTP_HEADERS, timeout=8)
            if resp.status_code != 200:
                continue
            root = ET.fromstring(resp.content)
            entries = root.findall(".//item")[:5]
            if not entries:
                entries = root.findall(".//{http://www.w3.org/2005/Atom}entry")[:5]
            for entry in entries:
                title_el = entry.find("title")
                if title_el is None:
                    title_el = entry.find("{http://www.w3.org/2005/Atom}title")
                link_el = entry.find("link")
                if link_el is None:
                    link_el = entry.find("{http://www.w3.org/2005/Atom}link")
                pub_el = entry.find("pubDate")
                if pub_el is None:
                    pub_el = entry.find("{http://www.w3.org/2005/Atom}updated")

                title = (title_el.text or "").strip() if title_el is not None else ""
                link = ""
                if link_el is not None:
                    link = (link_el.text or "").strip() or link_el.attrib.get("href", "")
                pub = (pub_el.text or "").strip()[:25] if pub_el is not None else ""

                if title:
                    rss_items.append({
                        "source": source_name,
                        "time": pub,
                        "title": title[:160],
                        "url": link or url,
                        "score": score_news_relevance(title) + 1,
                    })
        except Exception as exc:
            print(f"[WARN] RSS {source_name} skipped: {exc}")
    rss_items.sort(key=lambda x: x["score"], reverse=True)
    return rss_items[:15]


def summarize_quotes_for_prompt(quotes: Dict[str, Dict[str, Any]]) -> str:
    """将 44 只标的实时涨跌幅压缩为结构化行情快照文本。"""
    lines: List[str] = []

    t1_parts = []
    for t in [x for x in TRACKED_TICKERS if x["tier"] == 1]:
        q = quotes.get(t["qt"])
        if q:
            t1_parts.append(f"{t['name']}({t['code']}): {q['price']} ({q['pct']:+.2f}%)")
    if t1_parts:
        lines.append("【第1层实战焦点】" + " | ".join(t1_parts))

    sec_parts = []
    for sec_id, sec_name in SECTOR_CN_NAMES.items():
        members = [x for x in TRACKED_TICKERS if x["tier"] == 2 and x["sector"] == sec_id]
        valid = [(m["name"], quotes[m["qt"]]["pct"]) for m in members if m["qt"] in quotes and quotes[m["qt"]]["pct"] is not None]
        if valid:
            avg_pct = sum(v[1] for v in valid) / len(valid)
            top = max(valid, key=lambda v: v[1])
            bot = min(valid, key=lambda v: v[1])
            sec_parts.append(f"{sec_name} 均{avg_pct:+.2f}%（领涨:{top[0]}{top[1]:+.2f}% / 最弱:{bot[0]}{bot[1]:+.2f}%）")
    if sec_parts:
        lines.append("【第2层6大赛道实时轮动】\n  - " + "\n  - ".join(sec_parts))

    cn_wind = [f"{t['name']}{quotes[t['qt']]['pct']:+.2f}%" for t in TRACKED_TICKERS if t["sector"] == "CN_WIND" and t["qt"] in quotes]
    if cn_wind:
        lines.append("【第3层A股产业风向标】" + " | ".join(cn_wind))

    us_wind = [f"{t['code']}({t['name']}){quotes[t['qt']]['pct']:+.2f}%" for t in TRACKED_TICKERS if str(t["sector"]).startswith("US_") and t["qt"] in quotes]
    if us_wind:
        lines.append("【第3层海外美股13锚点】" + " | ".join(us_wind))

    return "\n".join(lines)


def build_prompts(
    now_bjt: datetime,
    slot_label: str,
    slot_focus: str,
    water: Dict[str, Any],
    quote_summary: str,
    cn_news: List[Dict[str, Any]],
    us_rss: List[Dict[str, Any]],
) -> Tuple[str, str]:
    """构造五层语义图谱 + 多空辩论 + A股三大祖训审计 Prompt。"""
    date_str = now_bjt.strftime("%Y-%m-%d")
    time_str = now_bjt.strftime("%H:%M")

    system_prompt = """你是我的专属「AI硬科技 A股财经情报审计官」。
【核心原则】
1. 美股与硅谷硬科技只做前端产业催化雷达，A股（通信ETF国泰 SH515880、科创半导体ETF SH588170、狙击标的锐捷网络 SZ301165 及 6 大 AI 硬件观察赛道）才是主战场。
2. 零编造铁律：严格基于下方提供的实时行情、大盘数据、财联社电报与海外一手 RSS 综合研判，严禁凭空编造未出现在素材中的股价、订单金额或虚构新闻。
3. 账户权限护栏：688 开头科创板标的（中芯国际、寒武纪、海光信息、华丰科技、长鑫科技、宇树科技）仅作为板块风向标，绝不给出直接买入建议，交易映射至 588170/562500 或非 688 观察池龙头。
4. 多空辩论（反共识挑刺机制）：每一条 P0/P1 情报必须强制写出 `counterView`（反方挑刺）——一致利好重点挑刺高开兑现风险或证伪点；利空重点评估是否情绪错杀或反向利好国产替代。
5. A股三大祖训强制应用：
   - 祖训一【高开就跑/预期一致杀】：一致利好大幅高开时，持仓（515880/588170）优先考虑活跃仓高抛做T降本，锐捷网络严禁竞价追高。
   - 祖训二【三日/三波冲高不破前高必回落】：放量滞涨果断减仓，不右侧追买。
   - 祖训三【早盘急跌不慌割，尾盘急拉非奸即盗】：尤其 14:25 尾盘班次，严防 14:30 后无新催化偷袭急拉诱多。
6. 严格只输出一个合法 JSON 对象，不要包含任何多余寒暄文字。"""

    news_blob = "\n".join(
        f"- [{i+1}] ({n['source']} {n['time']}) {n['title']} | {n['content']} | URL:{n['url']}"
        for i, n in enumerate(cn_news)
    ) or "（暂无财联社电报返回）"

    rss_blob = "\n".join(
        f"- [{i+1}] ({r['source']} {r['time']}) {r['title']} | URL:{r['url']}"
        for i, r in enumerate(us_rss)
    ) or "（暂无海外RSS返回）"

    user_prompt = f"""当前时间：{date_str} {time_str} (北京时间)
本次运行班次：【{slot_label}】
本班次核心审计侧重：{slot_focus}

=== 一、大盘资金水温 ===
指数：{json.dumps(water.get('indices', {}), ensure_ascii=False)}
两市实时/最新成交额：{water.get('total_turnover_yi') or '未取得'} 亿元
两融余额：{water.get('margin_balance_summary')}

=== 二、44只核心标的实时快照与6大赛道轮动 ===
{quote_summary}

=== 三、最新国内快讯/电报（已按AI硬科技与政策初筛） ===
{news_blob}

=== 四、最新海外一手硬科技 RSS ===
{rss_blob}

请从以上真实素材中去重、过滤水文，提炼出 5~7 条最具交易价值的 P0/P1 情报（P0 最多 3 条，P1 最多 4 条），严格按以下 JSON Schema 输出（字数控制在 5 分钟阅读量内）：
{{
  "dateStr": "{date_str}",
  "dateLabel": "{date_str} {slot_label}",
  "slot": "{slot_label}",
  "pulse": [
    {{ "style": "macro", "eyebrow": "🔵 外围算力与宏观温度", "title": "18字内精炼标题", "desc": "75字内概括美股13锚与宏观信号" }},
    {{ "style": "policy", "eyebrow": "🔴 A股资金与政策水温", "title": "18字内精炼标题", "desc": "75字内概括大盘成交/两融/6大赛道轮动" }},
    {{ "style": "risk", "eyebrow": "🟠 本班次主线与纪律提醒", "title": "18字内精炼标题", "desc": "75字内针对515880/588170/锐捷网络给出祖训纪律提示" }}
  ],
  "intelList": [
    {{
      "id": "C1",
      "priority": "P0",
      "grade": "A",
      "discType": "WARN",
      "discTag": "⚠️ 谨防一致高开兑现",
      "title": "情报主标题",
      "fact": "一句话硬事实（含时间与关键数据）",
      "mapping": "对持仓ETF/锐捷网络及观察池具体标的的传导逻辑",
      "action": "结合当前班次与A股三大祖训的盘前/盘中应对",
      "counterView": "反方研究员挑刺：指出该消息的潜在预期差、证伪点、高开陷阱或错杀反逻辑",
      "mappedCodes": ["SH515880", "SH588170", "SZ301165"],
      "sourceLabel": "信源名称",
      "url": "素材中对应的真实URL"
    }}
  ]
}}
说明：grade 仅允许 "A"、"B"、"C"；discType 仅允许 "WARN"、"EVAL"、"TRACK"；mappedCodes 请使用标准代码如 SH515880、SH588170、SZ301165、SZ300308、SZ300502、SZ300394、SH601869、SH600487、SZ301308、SH600584、SZ002156、SZ002837、SZ300870、SH601138、SZ002916、SH562500、NVDA、LITE 等。"""

    return system_prompt, user_prompt


def extract_json_from_text(raw: str) -> Dict[str, Any]:
    """容错提取模型返回的 JSON 对象。"""
    cleaned = raw.strip()
    m = re.search(r"```(?:json)?\s*([\s\S]*?)```", cleaned, re.IGNORECASE)
    if m:
        cleaned = m.group(1).strip()
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("模型输出中未找到有效 JSON 对象")
    return json.loads(cleaned[start:end + 1])


def call_gemini_pure_text(system_prompt: str, user_prompt: str) -> Optional[Dict[str, Any]]:
    """调用 Gemini API（纯文本高阶推理，不触发 Google Search 免费层 429 限制）。"""
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None

    preferred_model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip() or "gemini-3.8-flash"
    candidate_models = [preferred_model]
    for fallback_m in ("gemini-3.8-flash", "gemini-4-hydrogen", "gemini-2.5-flash-lite"):
        if fallback_m not in candidate_models:
            candidate_models.append(fallback_m)

    for model in candidate_models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        is_g4 = model.startswith("gemini-4")
        gen_cfg: Dict[str, Any] = (
            {"thinkingConfig": {"thinkingLevel": "MEDIUM"}, "responseMimeType": "application/json"}
            if is_g4
            else {"temperature": 0.2, "responseMimeType": "application/json"}
        )
        payload = {
            "systemInstruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"parts": [{"text": user_prompt}]}],
            "generationConfig": gen_cfg,
        }
        max_attempts = 3 if model in ("gemini-3.8-flash", "gemini-4-hydrogen") else 2
        for attempt in range(1, max_attempts + 1):
            try:
                print(f"[INFO] Calling Gemini model: {model} (attempt {attempt}/{max_attempts}, pure synthesis)...")
                resp = requests.post(
                    url,
                    headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
                    json=payload,
                    timeout=90,
                )
                if resp.status_code != 200:
                    print(f"[WARN] Gemini {model} returned HTTP {resp.status_code}: {resp.text[:260]}")
                    if resp.status_code in (429, 503) and attempt < max_attempts:
                        time.sleep(2 * attempt)
                        continue
                    break
                data = resp.json()
                parts = data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
                text = "\n".join(p.get("text", "") for p in parts if not p.get("thought"))
                parsed = extract_json_from_text(text)
                parsed["engineModel"] = model
                return parsed
            except Exception as exc:
                print(f"[WARN] Gemini {model} attempt {attempt} failed: {exc}")
                if attempt < max_attempts:
                    time.sleep(2 * attempt)
    return None


def call_openai_compatible(system_prompt: str, user_prompt: str) -> Optional[Dict[str, Any]]:
    """备用通道：支持 DeepSeek / 硅基流动 / 通义千问等 OpenAI 兼容接口。"""
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return None
    base_url = os.getenv("OPENAI_BASE_URL", "https://api.deepseek.com/v1").rstrip("/")
    model = os.getenv("OPENAI_MODEL", "deepseek-chat").strip() or "deepseek-chat"
    try:
        print(f"[INFO] Calling OpenAI-compatible model: {model} @ {base_url}...")
        resp = requests.post(
            f"{base_url}/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": model,
                "temperature": 0.2,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            },
            timeout=90,
        )
        if resp.status_code != 200:
            print(f"[WARN] OpenAI-compatible HTTP {resp.status_code}: {resp.text[:260]}")
            return None
        content = resp.json()["choices"][0]["message"]["content"]
        parsed = extract_json_from_text(content)
        parsed["engineModel"] = model
        return parsed
    except Exception as exc:
        print(f"[WARN] OpenAI-compatible call failed: {exc}")
        return None


def build_rule_based_fallback(
    now_bjt: datetime,
    slot_label: str,
    water: Dict[str, Any],
    quotes: Dict[str, Dict[str, Any]],
    cn_news: List[Dict[str, Any]],
    us_rss: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """未配置 API Key 或模型临时不可用时，启用纯规则直抓兜底。"""
    date_str = now_bjt.strftime("%Y-%m-%d")
    t1_desc = " / ".join(
        f"{t['name']}{quotes[t['qt']]['pct']:+.2f}%"
        for t in TRACKED_TICKERS if t["tier"] == 1 and t["qt"] in quotes
    ) or "等待行情连接"
    us_desc = " / ".join(
        f"{t['code']}{quotes[t['qt']]['pct']:+.2f}%"
        for t in TRACKED_TICKERS if t["code"] in ("NVDA", "AVGO", "LITE", "ANET", "TSM") and t["qt"] in quotes
    ) or "外围行情待更新"

    intel_list = []
    for idx, n in enumerate(cn_news[:5]):
        intel_list.append({
            "id": f"R{idx+1}",
            "priority": "P0" if idx < 2 else "P1",
            "grade": "B",
            "discType": "TRACK",
            "discTag": "📌 规则直抓电报",
            "title": n["title"],
            "fact": n["content"],
            "mapping": "由云端规则引擎按 AI 硬科技关键词初筛，请结合对应板块实时涨跌幅研判。",
            "action": "遵循三大祖训：高开不追、放量滞涨减仓、尾盘急拉谨防诱多。",
            "counterView": "当前为免 Key 规则直抓模式，建议配好 GEMINI_API_KEY 或 DeepSeek Key 解锁 AI 多空深度挑刺。",
            "mappedCodes": ["SH515880", "SH588170", "SZ301165"],
            "sourceLabel": f"{n['source']} ({n['time']})",
            "url": n["url"],
        })

    return {
        "dateStr": date_str,
        "dateLabel": f"{date_str} {slot_label} · 规则直抓",
        "slot": slot_label,
        "engineModel": "rule-based-fallback",
        "pulse": [
            {"style": "macro", "eyebrow": "🔵 外围算力温度", "title": "美股核心锚点快照", "desc": us_desc},
            {"style": "policy", "eyebrow": "🔴 A股资金水温", "title": f"两市成交 {water.get('total_turnover_yi') or '—'} 亿", "desc": f"{water.get('margin_balance_summary')}"},
            {"style": "risk", "eyebrow": "🟠 核心关注动态", "title": slot_label, "desc": f"第1层焦点：{t1_desc}。严格遵守高开兑现与三大祖训。"},
        ],
        "intelList": intel_list,
        "appendixLinks": [{"title": r["title"], "source": r["source"], "url": r["url"]} for r in us_rss[:6]],
    }


def main() -> None:
    now_bjt = datetime.now(BJT)
    slot_label, slot_focus = detect_slot(now_bjt)
    print(f"[INFO] === 启动方案 C 云端采集引擎 | 北京时间 {now_bjt.strftime('%Y-%m-%d %H:%M:%S')} | 班次: {slot_label} ===")

    all_qt_codes = [t["qt"] for t in TRACKED_TICKERS]
    quotes = fetch_qt_quotes(all_qt_codes)
    print(f"[INFO] 已获取实时行情标的: {len(quotes)}/{len(all_qt_codes)}")

    water = fetch_market_water_temp()
    cn_news = fetch_cls_telegraphs(limit=90)
    us_rss = fetch_overseas_rss()
    print(f"[INFO] 已初筛国内电报: {len(cn_news)} 条 | 海外硬科技 RSS: {len(us_rss)} 条")

    quote_summary = summarize_quotes_for_prompt(quotes)
    sys_prompt, usr_prompt = build_prompts(now_bjt, slot_label, slot_focus, water, quote_summary, cn_news, us_rss)

    result = call_gemini_pure_text(sys_prompt, usr_prompt)
    if result is None:
        result = call_openai_compatible(sys_prompt, usr_prompt)
    if result is None:
        print("[WARN] 未获取到 AI 模型输出，启用纯规则直抓兜底模式。")
        result = build_rule_based_fallback(now_bjt, slot_label, water, quotes, cn_news, us_rss)

    result["generatedAt"] = now_bjt.isoformat()
    result["dateStr"] = result.get("dateStr") or now_bjt.strftime("%Y-%m-%d")
    model_tag = result.get("engineModel", "AI")
    result["dateLabel"] = f"{result['dateStr']} {slot_label} ({model_tag})"
    result["isLiveAi"] = True

    existing_appendix = result.get("appendixLinks") if isinstance(result.get("appendixLinks"), list) else []
    rss_appendix = [{"title": f"[海外RSS] {r['title']}", "source": r["source"], "url": r["url"]} for r in us_rss[:6]]
    result["appendixLinks"] = existing_appendix + rss_appendix

    json_text = json.dumps(result, ensure_ascii=False, indent=2)
    with open("latest_intel.json", "w", encoding="utf-8") as f_json:
        f_json.write(json_text + "\n")

    js_text = (
        f"// Auto-generated by fetch_and_analyze.py at {result['generatedAt']}\n"
        f"window.__LATEST_INTEL__ = {json_text};\n"
    )
    with open("latest_intel.js", "w", encoding="utf-8") as f_js:
        f_js.write(js_text)

    print(f"[SUCCESS] 已成功生成 latest_intel.js 与 latest_intel.json（共 {len(result.get('intelList', []))} 条分级情报）。")


if __name__ == "__main__":
    main()
