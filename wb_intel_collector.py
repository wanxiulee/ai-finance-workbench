# -*- coding: utf-8 -*-
"""
AI 硬科技财经情报工作台 —— 采集脚本（纯标准库 / 防爬虫增强版）

零第三方库；Python 3.13 / 3.15 严格兼容。
时区时间一律使用 datetime.now(timezone(timedelta(hours=8)))，禁止已弃用的 utcnow()。
所有文件写入采用原子替换（.tmp -> os.replace）。

运行方式：
    python wb_intel_collector.py
"""

import os
import re
import sys
import ssl
import json
import gzip
import time
import random
import hashlib
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta

# ----------------------------- 常量与路径 -----------------------------

WORKDIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(WORKDIR, "raw_digest.txt")

BJ_TZ = timezone(timedelta(hours=8))

# 统一请求头（Edge/Chrome 风格）
BASE_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Edg/124.0.0.0"
    ),
    "Accept": (
        "text/html,application/xhtml+xml,application/xml;q=0.9,"
        "image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7"
    ),
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Accept-Encoding": "gzip",
    "Connection": "keep-alive",
}


# ----------------------------- 通用请求 -----------------------------

def fetch_url(url, referer="", encoding="utf-8", timeout=8):
    """统一请求：模拟浏览器头 + gzip 自动解压 + 指定编码解码。失败返回空 bytes。"""
    headers = dict(BASE_HEADERS)
    if referer:
        headers["Referer"] = referer

    req = urllib.request.Request(url, headers=headers)
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            raw = resp.read()
            enc = (resp.headers.get("Content-Encoding") or "").lower()
            if "gzip" in enc:
                try:
                    raw = gzip.decompress(raw)
                except Exception:
                    # 解压失败说明响应体并非合法 gzip，继续按文本解码只会产出脏数据
                    return ""
            # 实际编码优先取响应头 charset
            ctype = resp.headers.get("Content-Type") or ""
            m = re.search(r"charset=([\w-]+)", ctype, re.I)
            if m:
                encoding = m.group(1)
            return raw.decode(encoding, errors="replace")
    except Exception:
        return ""


def jitter():
    """跨站点随机防风控间隔。"""
    time.sleep(random.uniform(0.4, 1.1))


# ----------------------------- 班次识别 -----------------------------

def detect_slot(now):
    """按北京时间自动识别班次。"""
    hm = now.hour * 100 + now.minute
    if hm < 1030:
        return "08:50 盘前定调"
    if hm < 1400:
        return "12:05 午休复盘"
    return "23:00 晚间与次日盘前总复盘"


# ----------------------------- 一、行情直连 -----------------------------

INDEX_CODES = ["sh000001", "sz399001", "sz399006", "sh000688"]

QUOTE_CODES = [
    # 焦点池
    "sh515880", "sh588170", "sz301165",
    # 观察池
    "sz300308", "sz300502", "sz300394", "sh601869", "sh600487", "sz002396",
    "sz301308", "sz301666", "sz300475", "sh600584", "sz002156", "sz301660",
    "sz159516", "sz002837", "sz300870", "sz300442", "sh601138", "sz002916",
    "sh562500", "sz300115", "sz002230",
    # 风向标与美股锚
    "sh688981", "sh688256", "sh688041", "sh688629", "sz002261", "sh688825",
    "sh688836",
    "usNVDA", "usAVGO", "usAMD", "usTSM", "usASML", "usLITE", "usCOHR",
    "usANET", "usGOOGL", "usMSFT", "usCRWV", "usVRT", "usMU",
]

# 名称映射（用于输出标注，腾讯接口本身不带中文名）
QUOTE_NAMES = {
    "sh515880": "通信ETF(国泰)", "sh588170": "科创半导体ETF", "sz301165": "锐捷网络",
    "sz300308": "中际旭创", "sz300502": "新易盛", "sz300394": "天孚通信",
    "sh601869": "长飞光纤", "sh600487": "亨通光电", "sz002396": "星网锐捷",
    "sz301308": "江波龙", "sz301666": "大普微-UW", "sz300475": "香农芯创",
    "sh600584": "长电科技", "sz002156": "通富微电", "sz301660": "粤芯半导体-U",
    "sz159516": "半导体设备ETF", "sz002837": "英维克", "sz300870": "欧陆通",
    "sz300442": "润泽科技", "sh601138": "工业富联", "sz002916": "深南电路",
    "sh562500": "机器人ETF", "sz300115": "长盈精密", "sz002230": "科大讯飞",
    "sh688981": "中芯国际", "sh688256": "寒武纪", "sh688041": "海光信息",
    "sh688629": "华丰科技", "sz002261": "拓维信息", "sh688825": "长鑫科技",
    "sh688836": "宇树科技-W",
    "usNVDA": "英伟达NVDA", "usAVGO": "博通AVGO", "usAMD": "AMD",
    "usTSM": "台积电TSM", "usASML": "阿斯麦ASML", "usLITE": "Lumentum",
    "usCOHR": "Coherent", "usANET": "Arista", "usGOOGL": "谷歌GOOGL",
    "usMSFT": "微软MSFT", "usCRWV": "CoreWeave", "usVRT": "Vertiv",
    "usMU": "美光MU",
}

QT_URL = "https://qt.gtimg.cn/q=" + ",".join(INDEX_CODES + QUOTE_CODES)


def parse_quote_line(line):
    """解析单条腾讯行情：返回 dict 或 None。"""
    m = re.match(r'v_(\w+)="([^"]*)"', line.strip())
    if not m:
        return None
    code, body = m.group(1), m.group(2)
    parts = body.split("~")
    if len(parts) < 40:
        return None
    try:
        return {
            "code": code,
            "name": parts[1] if parts[1] else QUOTE_NAMES.get(code, code),
            "price": parts[3],
            "pct": parts[32],
            "amount": parts[37],
            # A股/指数 p[37] 单位为万元；美股 p[37] 为美元原值，输出时必须区分单位
            "amount_unit": "美元" if code.lower().startswith("us") else "万",
        }
    except IndexError:
        return None


def collect_quotes():
    """抓取大盘指数与核心标的最新行情。返回 (list, ok_bool)。"""
    raw = fetch_url(QT_URL, referer="https://finance.qq.com/", encoding="gbk")
    rows = []
    ok = False
    for line in raw.splitlines():
        line = line.strip()
        if not line.startswith("v_"):
            continue
        item = parse_quote_line(line)
        if item:
            item["is_index"] = item["code"] in INDEX_CODES
            rows.append(item)
    if rows:
        ok = True
    return rows, ok


# ----------------------------- 二、国内电报三通道 -----------------------------

# 财联社电报：2026 年改版后，nodeapi/updateTelegraphList 与 nodeapi/telegraphList
# 均已 404 下线，现行可用接口为 /api/cache?name=telegraph + sign 签名（对照 RSSHub）。
CLS_URL = "https://www.cls.cn/api/cache?name=telegraph"
SINA_URL = (
    "https://zhibo.sina.com.cn/api/zhibo/feed?"
    "page=1&page_size=50&zhibo_id=152"
)
EM_URL = (
    "https://np-listapi.eastmoney.com/comm/web/getFastNewsList?"
    "client=web&biz=web_724&fastColumn=102&sortEnd=&pageSize=50&req_trace=1"
)

KEYWORDS = [
    "算力", "AI", "人工智能", "光模块", "CPO", "OCS", "光通信", "空芯光纤",
    "光纤", "800G", "1.6T", "半导体", "芯片", "存储", "液冷", "昇腾",
    "机器人", "人形机器人", "国常会", "平准基金", "两融", "融资融券",
    "关税", "美联储", "英伟达", "博通", "台积电", "数据中心", "GPU",
    "服务器", "大模型", "ASML", "HBM", "光器件", "光引擎",
]


def cls_sign(params):
    """财联社 sign：md5(sha1(按键名排序后的 query string))。

    参数按 key 升序拼接成 "k=v&k=v"，取 sha1 的 hexdigest 再 md5。
    """
    s = "&".join("%s=%s" % (k, params[k]) for k in sorted(params))
    sha1 = hashlib.sha1(s.encode("utf-8")).hexdigest()
    return hashlib.md5(sha1.encode("utf-8")).hexdigest()


def cls_fetch():
    """财联社电报（/api/cache?name=telegraph + 签名）。响应结构异常一律降级为空列表。"""
    items = []
    try:
        params = {"app": "CailianpressWeb", "os": "web", "sv": "8.7.9"}
        sign = cls_sign(params)
        qs = "&".join("%s=%s" % (k, params[k]) for k in sorted(params))
        url = "%s&%s&sign=%s" % (CLS_URL, qs, sign)
        raw = fetch_url(url, referer="https://www.cls.cn/telegraph")
        if not raw:
            return []
        data = json.loads(raw)
        if not isinstance(data, dict):
            return []
        roll = (data.get("data") or {}).get("roll_data") or []
        if not isinstance(roll, list):
            return []
        for it in roll:
            if not isinstance(it, dict):
                continue
            title = str(it.get("title") or "").strip()
            brief = str(it.get("brief") or "").strip()
            ctime = it.get("ctime") or it.get("time") or ""
            if title or brief:
                items.append({
                    "source": "财联社电报",
                    "time": str(ctime),
                    "title": title or brief,
                    "content": brief or title,
                })
    except Exception:
        return items
    return items


def sina_fetch():
    """新浪财经 7x24。响应结构异常一律降级为空列表。"""
    items = []
    try:
        raw = fetch_url(SINA_URL, referer="https://finance.sina.com.cn/7x24/")
        if not raw:
            return []
        data = json.loads(raw)
        if not isinstance(data, dict):
            return []
        result = data.get("result") or {}
        feed = (result.get("data") or {}) if isinstance(result, dict) else {}
        feed_list = (feed.get("feed") or {}) if isinstance(feed, dict) else {}
        lst = (feed_list.get("list") or []) if isinstance(feed_list, dict) else []
        if not isinstance(lst, list):
            return []
        for it in lst:
            if not isinstance(it, dict):
                continue
            rich = str(it.get("rich_text") or "").strip()
            title = str(it.get("text") or "").strip()
            ctime = it.get("create_time") or ""
            content = rich or title
            if content:
                items.append({
                    "source": "新浪财经7x24",
                    "time": str(ctime),
                    "title": title,
                    "content": content,
                })
    except Exception:
        return items
    return items


def em_fetch():
    """东方财富 7x24 兜底。响应结构异常一律降级为空列表。"""
    items = []
    try:
        raw = fetch_url(EM_URL, referer="https://kuaixun.eastmoney.com/")
        if not raw:
            return []
        data = json.loads(raw)
        if not isinstance(data, dict):
            return []
        lst = data.get("data") or {}
        fastlist = (lst.get("fastNewsList") or []) if isinstance(lst, dict) else []
        if not isinstance(fastlist, list):
            return []
        for it in fastlist:
            if not isinstance(it, dict):
                continue
            title = str(it.get("title") or "").strip()
            summary = str(it.get("summary") or "").strip()
            ctime = it.get("showTime") or it.get("showtime") or ""
            if title:
                items.append({
                    "source": "东方财富7x24",
                    "time": str(ctime),
                    "title": title,
                    "content": summary or title,
                })
    except Exception:
        return items
    return items


def parse_ts_to_epoch(raw):
    """把各通道异构时间戳归一为 epoch 秒；无法解析返回 0。

    财联社 ctime 为 epoch 秒（字符串），新浪 create_time / 东财 showTime 为
    "YYYY-MM-DD HH:MM:SS" 字符串。直接按字符串排序会把两种格式混排，
    导致同分快讯的新旧顺序完全错乱。
    """
    s = str(raw or "").strip()
    if not s:
        return 0
    if s.isdigit():
        v = int(s)
        if v > 10_000_000_000:      # 毫秒
            v //= 1000
        return v if 946684800 <= v <= 4102444800 else 0
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y/%m/%d %H:%M:%S"):
        try:
            dt = datetime.strptime(s, fmt).replace(tzinfo=BJ_TZ)
            return int(dt.timestamp())
        except ValueError:
            continue
    return 0


def epoch_to_bj_str(epoch):
    """epoch 秒 -> 北京时间字符串；0 返回空串。"""
    if not epoch:
        return ""
    try:
        return datetime.fromtimestamp(epoch, BJ_TZ).strftime("%Y-%m-%d %H:%M:%S")
    except (OverflowError, OSError, ValueError):
        return ""


def score_news(item):
    """按关键词打分。"""
    text = item.get("title", "") + " " + item.get("content", "")
    score = 0
    for kw in KEYWORDS:
        if kw in text:
            score += 1
    return score


def collect_news():
    """三通道互备抓取 -> 去重 -> 打分 -> 前 25 条。返回 (list, counts)。"""
    counts = {"cls": 0, "sina": 0, "em": 0}
    cls_items = cls_fetch()
    counts["cls"] = len(cls_items)
    jitter()

    sina_items = sina_fetch()
    counts["sina"] = len(sina_items)
    jitter()

    em_items = []
    if len(cls_items) + len(sina_items) < 20:
        em_items = em_fetch()
        counts["em"] = len(em_items)
        jitter()

    all_items = cls_items + sina_items + em_items
    # 打分并保留得分>0
    scored = []
    seen = set()
    for it in all_items:
        key = (it.get("title") or "").strip()
        if not key or key in seen:
            continue
        s = score_news(it)
        if s > 0:
            seen.add(key)
            it["score"] = s
            scored.append(it)

    for it in scored:
        it["ts_epoch"] = parse_ts_to_epoch(it.get("time"))
        it["time_norm"] = epoch_to_bj_str(it["ts_epoch"]) or str(it.get("time", ""))
    # 同分按时间倒序（最新优先）；时间戳已归一为 epoch，避免跨格式字符串混排
    scored.sort(key=lambda x: (-x["score"], -x.get("ts_epoch", 0)))
    return scored[:25], counts


# ----------------------------- 三、海外 RSS -----------------------------

RSS_FEEDS = [
    ("NVIDIA Blog", "https://blogs.nvidia.com/feed/"),
    ("Google AI Blog", "https://blog.google/technology/ai/rss/"),
    ("OpenAI News", "https://openai.com/news/rss.xml"),
    ("ServeTheHome", "https://www.servethehome.com/feed/"),
]


def rss_fetch(url):
    """单源 RSS 抓取，异常绝不外抛。返回 [(title, link), ...]。"""
    try:
        raw = fetch_url(url, referer=url, encoding="utf-8", timeout=8)
        if not raw:
            return []
        root = ET.fromstring(raw)
        out = []
        for item in root.iter("item"):
            title = link = ""
            t = item.find("title")
            l = item.find("link")
            if t is not None and t.text:
                title = t.text.strip()
            if l is not None and l.text:
                link = l.text.strip()
            if title:
                out.append((title, link))
        return out[:4]
    except Exception:
        return []


def collect_rss():
    """抓取全部海外 RSS，单源隔离容错。返回 (list, count)。"""
    out = []
    for name, url in RSS_FEEDS:
        entries = rss_fetch(url)
        for title, link in entries:
            out.append({"source": name, "title": title, "link": link})
        jitter()
    return out, len(out)


# ----------------------------- 原子写入 -----------------------------

def atomic_write(path, text):
    """原子替换：先写 .tmp 再 os.replace；失败时清理临时文件，绝不留下半成品。"""
    tmp = path + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except Exception:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except OSError:
            pass
        raise


# ----------------------------- 主流程 -----------------------------

def main():
    now = datetime.now(BJ_TZ)
    slot = detect_slot(now)
    stamp = now.strftime("%Y-%m-%d %H:%M:%S")
    py_ver = "%d.%d.%d" % (sys.version_info.major,
                           sys.version_info.minor,
                           sys.version_info.micro)

    # 行情
    quotes, quotes_ok = collect_quotes()
    jitter()

    # 电报
    news, counts = collect_news()

    # RSS
    rss, rss_count = collect_rss()

    # 组装输出文本
    L = []
    L.append("=" * 60)
    L.append("AI 硬科技财经情报工作台 · 采集结果")
    L.append("采集时间(北京): %s" % stamp)
    L.append("班次: %s" % slot)
    L.append("=" * 60)

    L.append("")
    L.append("【一、大盘指数】")
    for q in quotes:
        if q["is_index"]:
            L.append("  %s %s  价格=%s  涨跌=%s%%  成交额=%s%s"
                     % (q["code"], q["name"], q["price"], q["pct"],
                        q["amount"], q.get("amount_unit", "万")))

    L.append("")
    L.append("【二、核心标的行情】")
    for q in quotes:
        if not q["is_index"]:
            L.append("  %s %s  价格=%s  涨跌=%s%%  成交额=%s%s"
                     % (q["code"], q["name"], q["price"], q["pct"],
                        q["amount"], q.get("amount_unit", "万")))

    L.append("")
    L.append("【三、国内电报快讯 Top%d（三通道互备去重打分）】" % len(news))
    for i, n in enumerate(news, 1):
        L.append("  %02d. [%s] %s" % (i, n["source"], n["title"]))
        if n.get("content") and n["content"] != n["title"]:
            L.append("      %s" % n["content"][:160])
        L.append("      (时间:%s 得分:%s)" % (n.get("time_norm", n.get("time", "")), n.get("score", 0)))

    L.append("")
    L.append("【四、海外一手硬科技 RSS】")
    for i, r in enumerate(rss, 1):
        L.append("  %02d. [%s] %s" % (i, r["source"], r["title"]))
        L.append("      %s" % r["link"])

    L.append("")
    L.append("=" * 60)
    L.append("数据源: 腾讯行情 / 财联社 / 新浪7x24 / 东财7x24 / NVIDIA / GoogleAI / OpenAI / STH")

    text = "\n".join(L) + "\n"
    atomic_write(OUTPUT, text)

    # 单行 JSON 状态摘要
    summary = {
        "status": "ok" if quotes_ok else "partial",
        "python_ver": py_ver,
        "slot": slot,
        "quotes_ok": quotes_ok,
        "quotes_count": len(quotes),
        "cls_count": counts["cls"],
        "sina_count": counts["sina"],
        "em_count": counts["em"],
        "us_rss_count": rss_count,
        "ts": stamp,
    }
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
