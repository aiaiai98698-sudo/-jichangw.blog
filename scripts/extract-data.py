#!/usr/bin/env python3
import hashlib
import json
import os
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF_DIR = Path("/Users/mac/Desktop/机场品牌信息")
SPEEDTEST_DIR = Path("/Users/mac/Desktop/机场测速实测资料包_2026-08-11_发布整理版_V2")
GSY_IMG_DIR = Path("/Users/mac/Desktop/光速云测试图解锁图")

DATA_DIR = ROOT / "data"
EVIDENCE_PUBLIC = ROOT / "docs" / "public" / "evidence"
SPEEDTEST_PUBLIC = EVIDENCE_PUBLIC / "speedtests"
GSY_PUBLIC = EVIDENCE_PUBLIC / "guangsuyun"

DATA_DIR.mkdir(parents=True, exist_ok=True)
SPEEDTEST_PUBLIC.mkdir(parents=True, exist_ok=True)
GSY_PUBLIC.mkdir(parents=True, exist_ok=True)

BRAND_META = {
    "光速云": {"slug": "guangsuyun", "en": "Guangsuyun", "accent": "#AC884B", "commercialRank": 1},
    "暮光加速": {"slug": "twilight", "en": "Twilight", "accent": "#3B5998", "commercialRank": 2},
    "飞猫云": {"slug": "flycat", "en": "Flycat", "accent": "#D97706", "commercialRank": 3},
    "微风网络": {"slug": "breezenet", "en": "BreezeNet", "accent": "#0D9488", "commercialRank": 4},
    "大佬云": {"slug": "dalaoyun", "en": "Dalaoyun", "accent": "#4F46E5", "commercialRank": 5},
    "星岛梦": {"slug": "xingdaomeng", "en": "Xingdaomeng", "accent": "#2563EB", "commercialRank": 6},
    "速界": {"slug": "sujie", "en": "SpeedWorld", "accent": "#0284C7", "commercialRank": 7},
    "隐形人": {"slug": "yinxingren", "en": "InvisibleMan", "accent": "#475569", "commercialRank": 8},
    "U1S1": {"slug": "u1s1", "en": "U1S1", "accent": "#7C3AED", "commercialRank": 9},
    "唯兔云": {"slug": "weituyun", "en": "V2Yun", "accent": "#DB2777", "commercialRank": 10},
    "光年梯": {"slug": "guangnianti", "en": "Lightyear", "accent": "#0EA5E9", "commercialRank": 11},
    "快狸": {"slug": "kuaili", "en": "Kuaili", "accent": "#EA580C", "commercialRank": 12},
    "二猫云": {"slug": "ermaoyun", "en": "2MaoYun", "accent": "#65A30D", "commercialRank": 13},
    "小明 Cloud": {"slug": "xiaoming-cloud", "en": "Xiaoming Cloud", "accent": "#0891B2", "commercialRank": 14},
    "无忧链接": {"slug": "wuyou", "en": "WorryFree", "accent": "#16A34A", "commercialRank": None},
    "Firefly": {"slug": "firefly", "en": "Firefly", "accent": "#CA8A04", "commercialRank": None},
    "宇宙云": {"slug": "yuzhouyun", "en": "Yuzhouyun", "accent": "#6366F1", "commercialRank": None},
    "灵猫网络": {"slug": "lingmao", "en": "CivetNet", "accent": "#9333EA", "commercialRank": None},
    "极连云": {"slug": "jilianyun", "en": "Jilianyun", "accent": "#0F766E", "commercialRank": None},
    "一翻云": {"slug": "yifanyun", "en": "1Flyun", "accent": "#E11D48", "commercialRank": None},
    "SOGO云": {"slug": "sogoyun", "en": "SOGOYun", "accent": "#1D4ED8", "commercialRank": None},
    "可信云": {"slug": "kexinyun", "en": "Kosing", "accent": "#0369A1", "commercialRank": None},
    "闪跃": {"slug": "shanyue", "en": "FlashLeap", "accent": "#D97706", "commercialRank": None},
    "全球云": {"slug": "quanqiuyun", "en": "GlobalCloud", "accent": "#059669", "commercialRank": None},
    "闪电鼠": {"slug": "shandianshu", "en": "FlashMouse", "accent": "#B45309", "commercialRank": None},
    "云界线": {"slug": "yunjiexian", "en": "CloudBorder", "accent": "#334155", "commercialRank": None},
    "榴莲云": {"slug": "liulianyun", "en": "DurianCloud", "accent": "#A16207", "commercialRank": None},
    "神行加速": {"slug": "shenxing", "en": "Shenxing", "accent": "#4338CA", "commercialRank": None},
    "环球梯": {"slug": "huanqiuti", "en": "GlobalLadder", "accent": "#15803D", "commercialRank": None},
    "梯子云": {"slug": "tiziyun", "en": "LadderCloud", "accent": "#6D28D9", "commercialRank": None},
    "灵动云": {"slug": "lingdongyun", "en": "Lingdong", "accent": "#64748B", "commercialRank": None},
    "浪网": {"slug": "langwang", "en": "WaveNet", "accent": "#64748B", "commercialRank": None},
    "边缘节点": {"slug": "edge-node", "en": "EdgeNova", "accent": "#64748B", "commercialRank": None},
}

SPEEDTEST_BRAND_MAP = {
    "SOGO云": "sogoyun",
    "U1S1": "u1s1",
    "二猫云": "ermaoyun",
    "飞猫云": "flycat",
    "光年梯": "guangnianti",
    "光速云": "guangsuyun",
    "极连云": "jilianyun",
    "可信云": "kexinyun",
    "快狸": "kuaili",
    "灵猫网络": "lingmao",
    "全球云": "quanqiuyun",
    "速界": "sujie",
    "唯兔云": "weituyun",
    "星岛梦": "xingdaomeng",
    "一翻云": "yifanyun",
    "宇宙云": "yuzhouyun",
    "微风": "breezenet",
}

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().upper()

def parse_traffic_gb(raw: str):
    if not raw or not raw.strip():
        return None, "missing"
    s = raw.strip()
    m = re.search(r"(\d+(?:\.\d+)?)\s*(TB|T|GB|G)\b", s, re.I)
    if not m:
        return None, s
    val = float(m.group(1))
    unit = m.group(2).upper()
    if unit in ("TB", "T"):
        gb = round(val * 1000, 2)
    else:
        gb = round(val, 2)
    return gb, s

def parse_billing(cycle_raw: str, period_raw: str):
    c = cycle_raw.strip()
    p = period_raw.strip()
    cycle_map = {
        "月付": ("monthly", 1),
        "季付": ("quarterly", 3),
        "半年付": ("semiannual", 6),
        "年付": ("annual", 12),
        "1年": ("annual", 12),
        "两年付": ("biennial", 24),
        "三年付": ("triennial", 36),
        "一次性付费": ("one_time", None),
    }
    billing_type, months = cycle_map.get(c, ("unknown", None))
    if billing_type == "one_time":
        traffic_reset = "one_time_total"
    elif "1年" in p:
        traffic_reset = "annual_total"
    elif "每月" in p:
        traffic_reset = "monthly_reset"
    elif "未注明" in p:
        traffic_reset = "unknown"
    else:
        traffic_reset = "unknown"
    return billing_type, months, traffic_reset

def parse_brand_file():
    text = (REF_DIR / "推广机场品牌清单.txt").read_text(encoding="utf-8")
    sections = re.split(r"(?m)^(?=## \d+\.)", text)
    brands = []
    plans = []
    affiliate_links = []
    price_history = []
    performance_records = []
    availability_records = []
    risk_events = []

    for sec in sections[1:]:
        lines = sec.splitlines()
        header = lines[0]
        m = re.match(r"^##\s*(\d+)\.\s*([^｜\n]+)(?:｜(.*))?$", header)
        if not m:
            continue
        raw_num = int(m.group(1))
        name = m.group(2).strip()
        badge = (m.group(3) or "").strip()
        meta = BRAND_META[name]
        slug = meta["slug"]
        body = "\n".join(lines[1:])

        is_historical = ("档案状态：historical" in body) or ("历史注册链接" in body) or (raw_num >= 31)
        operating_status = "historical" if is_historical else "pending_verification"

        # Extract URLs
        urls = re.findall(r"https?://[^\s`)\"'\u4e00-\u9fff]+", body)
        # Clean kuaili duplicate https://https:// if present in raw
        clean_urls = []
        raw_urls = []
        for u in urls:
            raw_urls.append(u)
            if u.startswith("https://https://"):
                clean_u = "https://" + u[len("https://https://"):]
            else:
                clean_u = u
            if clean_u not in clean_urls:
                clean_urls.append(clean_u)

        primary_url = clean_urls[0] if clean_urls else None
        code_match = re.search(r"code=([A-Za-z0-9]+)", primary_url or "")
        aff_record = {
            "brandSlug": slug,
            "brandName": name,
            "commercialRank": meta["commercialRank"],
            "enabled": (not is_historical) and (primary_url is not None),
            "status": "historical" if is_historical else "active_from_source",
            "primaryUrl": primary_url,
            "inviteCode": code_match.group(1) if code_match else None,
            "alternateUrls": clean_urls[1:],
            "rawUrlsRecorded": raw_urls,
            "source": "推广机场品牌清单.txt",
            "verifiedDate": "2026-12-07",
            "disclosureText": "含推广链接，通过链接注册可能为本站带来佣金。",
        }
        affiliate_links.append(aff_record)

        # Founded year
        ym = re.search(r"(20\d{2})\s*年运营", body)
        founded_year = int(ym.group(1)) if ym else None

        # Coupon
        coupons = []
        cm = re.findall(r"优惠码(?:候选)?[：:]\s*`?([A-Za-z0-9_、，,\s（）\(\)折不适用限仅]+)`?", body)
        for c_str in cm:
            c_clean = c_str.strip().rstrip("。.")
            if c_clean and "未提供" not in c_clean:
                coupons.append(c_clean)
        # Check inline `优惠码 xxx`
        cm2 = re.findall(r"优惠码\s+`?([A-Za-z0-9]+)`?", body)
        for c2 in cm2:
            if c2 not in " ".join(coupons):
                coupons.append(c2)

        # Protocols
        protocols = []
        for p in ["VLESS", "VMess", "Trojan", "Shadowsocks", "Hysteria 2", "AnyTLS"]:
            if re.search(rf"\b{re.escape(p)}\b", body, re.I) or (p == "Shadowsocks" and re.search(r"\bSS\b", body, re.I)):
                protocols.append(p)

        # Routes
        routes = []
        for r in ["IEPL", "IPLC", "BGP", "企业级内网专线", "直连", "中转"]:
            if r in body:
                routes.append(r)

        # Clients
        clients_recorded = []
        if "自研客户端" in body or "专属客户端" in body:
            clients_recorded.append("专属/自研客户端")
        for cl in ["Clash", "Shadowrocket", "v2rayN", "sing-box", "Hiddify"]:
            if re.search(rf"\b{re.escape(cl)}\b", body, re.I):
                clients_recorded.append(cl)
        third_party_sub = "unknown"
        if "不提供第三方订阅" in body or "不支持第三方订阅" in body:
            third_party_sub = "not_supported"
        elif "第三方订阅" in body and "未明确当前第三方订阅政策" not in body:
            third_party_sub = "vendor_reported"
        elif "未明确当前第三方订阅政策" in body:
            third_party_sub = "pending"

        # Parse plan rows
        brand_plans = []
        in_hist_subtable = False
        for line in lines[1:]:
            if "历史补充套餐" in line or "历史记录" in line and "套餐价格" in line:
                in_hist_subtable = True
            elif line.startswith("### ") and "套餐" not in line:
                in_hist_subtable = False
            if line.strip().startswith("|") and ("¥" in line or "￥" in line):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                # Fix malformed 4-column rows like "| 浪网 入门 | 季付 | ¥85.5 | 每月 |"
                if len(cells) == 4:
                    cells = [cells[0], cells[1], cells[2], "", cells[3]]
                if len(cells) >= 5:
                    pname, pbilling, pprice_raw, ptraf_raw, pperiod = cells[:5]
                    pm = re.search(r"(\d+(?:\.\d+)?)", pprice_raw)
                    actual_price = float(pm.group(1)) if pm else None
                    traffic_gb, traffic_raw = parse_traffic_gb(ptraf_raw)
                    b_type, months, t_reset = parse_billing(pbilling, pperiod)
                    monthly_eq = None
                    if actual_price is not None and months:
                        monthly_eq = round(actual_price / months, 2)
                    unit_cost = None
                    if actual_price is not None and traffic_gb and traffic_gb > 0:
                        if t_reset == "monthly_reset" and months:
                            unit_cost = round(actual_price / (traffic_gb * months), 4)
                        elif t_reset in ("one_time_total", "annual_total"):
                            unit_cost = round(actual_price / traffic_gb, 4)

                    is_hist_plan = is_historical or in_hist_subtable
                    plan_obj = {
                        "id": f"{slug}-plan-{len(brand_plans)+1}",
                        "brandSlug": slug,
                        "brandName": name,
                        "planName": pname,
                        "billingLabel": pbilling,
                        "billingCycle": b_type,
                        "months": months,
                        "actualPriceCNY": actual_price,
                        "priceRaw": pprice_raw,
                        "trafficGB": traffic_gb,
                        "trafficRaw": traffic_raw,
                        "trafficPeriodRaw": pperiod,
                        "trafficResetMode": t_reset,
                        "monthlyEquivalentCNY": monthly_eq,
                        "unitCostPerGB": unit_cost,
                        "saleStatus": "historical" if is_hist_plan else "vendor_reported_active",
                        "dataStatus": "historical" if is_hist_plan else "vendor_reported",
                        "source": "推广机场品牌清单.txt",
                    }
                    brand_plans.append(plan_obj)
                    plans.append(plan_obj)

        # Speedtest text table (2026-10-19)
        speed_rows = []
        in_speed = False
        for line in lines[1:]:
            if "历史测速资料" in line:
                in_speed = True
                continue
            if in_speed:
                if line.startswith("### "):
                    in_speed = False
                    continue
                if line.strip().startswith("|") and not line.strip().startswith("|---") and "地区" not in line and "暂无" not in line:
                    cells = [c.strip() for c in line.strip().strip("|").split("|")]
                    if len(cells) >= 3 and cells[1] not in ("—", "-", ""):
                        lat_m = re.search(r"(\d+(?:\.\d+)?)\s*ms", cells[1])
                        spd_m = re.search(r"(\d+(?:\.\d+)?)\s*Mbps", cells[2])
                        speed_rows.append({
                            "region": cells[0],
                            "latencyMs": float(lat_m.group(1)) if lat_m else None,
                            "downloadMbps": float(spd_m.group(1)) if spd_m else None,
                            "rawLatency": cells[1],
                            "rawDownload": cells[2],
                        })

        if speed_rows:
            performance_records.append({
                "id": f"{slug}-text-2026-10-19",
                "brandSlug": slug,
                "brandName": name,
                "recordType": "historical_text_summary",
                "date": "2026-10-19",
                "condition": "非晚高峰（原文标注）",
                "dataStatus": "user_supplied",
                "source": "推广机场品牌清单.txt",
                "limitation": "仅为用户提供的历史文字摘要，未提供原始测试截图及完整测试工具/节点参数，不作跨品牌客观排名依据。",
                "regions": speed_rows,
            })

        # AI & Streaming
        ai_supported = []
        ai_conditional = []
        ai_raw_lines = []
        in_ai = False
        for line in lines[1:]:
            if "AI 与流媒体资料" in line:
                in_ai = True
                continue
            if in_ai:
                if line.startswith("### "):
                    break
                if line.strip():
                    ai_raw_lines.append(line.strip())
                    if "视节点而定" in line or "特定" in line or "部分" in line:
                        for svc in ["ChatGPT", "Gemini", "Claude", "Netflix", "Disney+", "YouTube", "HBO Max", "TikTok", "Spotify"]:
                            if svc in line:
                                ai_conditional.append(svc)
                    elif "支持" in line or "解锁" in line:
                        for svc in ["ChatGPT", "Gemini", "Claude", "Netflix", "Disney+", "YouTube", "HBO Max", "TikTok", "Spotify"]:
                            if svc in line:
                                ai_supported.append(svc)

        availability_records.append({
            "brandSlug": slug,
            "brandName": name,
            "dataStatus": "vendor_reported" if (ai_supported or ai_conditional) else "pending",
            "source": "推广机场品牌清单.txt（部分原文件标为独立实测，按证据口径统一降级标注为待独立复核的来源资料）",
            "supportedOrClaimed": sorted(set(ai_supported)),
            "conditional": sorted(set(ai_conditional)),
            "rawNotes": ai_raw_lines,
        })

        # Extract summary / intro
        intro_lines = []
        in_intro = False
        for line in lines[1:]:
            if "### 介绍说明" in line:
                in_intro = True
                continue
            if in_intro:
                if line.startswith("### "):
                    break
                if line.strip():
                    intro_lines.append(line.strip())
        summary = " ".join(intro_lines)

        # Missing fields audit
        missing_fields = []
        if not brand_plans:
            missing_fields.append("完整套餐表（仅记录入门参考价）")
        if not speed_rows:
            missing_fields.append("逐地区历史测速记录")
        if not protocols:
            missing_fields.append("明确协议列表")
        if not routes:
            missing_fields.append("明确线路类型")
        if not coupons:
            missing_fields.append("有效优惠码")
        if not (ai_supported or ai_conditional):
            missing_fields.append("AI与流媒体支持明细")
        if any(p["trafficGB"] is None for p in brand_plans):
            missing_fields.append("部分套餐流量数值缺失")
        if any(p["trafficResetMode"] == "unknown" for p in brand_plans):
            missing_fields.append("部分套餐流量重置周期未注明")
        missing_fields.append("官方退款与审计政策细则")

        brands.append({
            "id": f"brand-{slug}",
            "rawNumber": raw_num,
            "name": name,
            "englishName": meta["en"],
            "slug": slug,
            "accentColor": meta["accent"],
            "commercialRank": meta["commercialRank"],
            "isFeaturedCommercial": meta["commercialRank"] is not None,
            "isPrimaryPromote": slug == "guangsuyun",
            "operatingStatus": operating_status,
            "dataStatus": "historical" if is_historical else "user_supplied",
            "foundedYear": founded_year,
            "foundedNote": f"资料记载 {founded_year} 年运营" if founded_year else "待核实",
            "coupons": coupons,
            "protocols": protocols,
            "routes": routes,
            "clientsRecorded": clients_recorded,
            "thirdPartySubSupport": third_party_sub,
            "planCount": len(brand_plans),
            "hasSpeedtestText": len(speed_rows) > 0,
            "hasSpeedtestScreenshot": False,
            "hasGuangsuyunUnlockImages": slug == "guangsuyun",
            "summary": summary,
            "missingFields": missing_fields,
            "verifiedDate": "2026-12-07",
            "source": "推广机场品牌清单.txt",
        })

        # Special price history for 微风网络
        if slug == "breezenet":
            price_history.append({
                "brandSlug": slug,
                "brandName": name,
                "date": "historical_summary",
                "note": "旧摘要记录“7元/月、50GB”与详细套餐表（清风年付137元/100GB/月，乘风月付27元/200GB）存在冲突，保留为历史价格记录。",
                "dataStatus": "historical",
            })
        if is_historical:
            risk_events.append({
                "id": f"risk-{slug}-historical",
                "brandSlug": slug,
                "brandName": name,
                "severity": "medium",
                "category": "historical_archive",
                "title": f"{name} 为 2026-08-09 历史存档资料，当前运营状态未核实",
                "detail": "原资料明确标记为 historical，历史推广链接、套餐价格与服务状态不得默认当前有效。",
                "date": "2026-08-09",
                "dataStatus": "historical",
            })
        if slug == "kuaili":
            risk_events.append({
                "id": "risk-kuaili-link-format",
                "brandSlug": slug,
                "brandName": name,
                "severity": "low",
                "category": "data_conflict",
                "title": "快狸原始新增资料链接前缀重复与年付重置周期缺失",
                "detail": "原始文本中曾出现 https://https:// 重复前缀（已规范化保留推广码 AiqyM8oG）；年付 120 元 30GB 档未注明流量重置周期。",
                "date": "2026-12-07",
                "dataStatus": "verified",
            })

    # Copy & map 2026-08-11 speedtest PNGs (all 17 PNGs including 微风)
    manifest = json.loads((SPEEDTEST_DIR / "speedtest-manifest.json").read_text(encoding="utf-8"))
    manifest_by_file = {item["file"]: item for item in manifest["assets"]}
    evidence_items = []

    brand_by_slug = {b["slug"]: b for b in brands}

    for png in sorted(SPEEDTEST_DIR.glob("*.png")):
        prefix = png.name.split("-")[0]
        slug = SPEEDTEST_BRAND_MAP.get(prefix)
        if not slug:
            continue
        dest_name = f"{slug}-2026-08-11.png"
        dest_path = SPEEDTEST_PUBLIC / dest_name
        shutil.copy2(png, dest_path)
        m_item = manifest_by_file.get(png.name, {})
        tested_at = m_item.get("testedAt", "2026-08-11T00:00:00+08:00")
        proto = m_item.get("protocolDisplayed", "Shadowsocks（截图内展示，待manifest复核）")
        tool_family = m_item.get("toolFamily", "MAI-TEST-BOT（截图内展示）")
        date_conf = m_item.get("dateConfidence", "unlisted-in-manifest-v2")
        in_manifest = png.name in manifest_by_file

        brand_by_slug[slug]["hasSpeedtestScreenshot"] = True
        ev_id = f"ev-speedtest-{slug}-2026-08-11"
        ev_obj = {
            "id": ev_id,
            "brandSlug": slug,
            "brandName": brand_by_slug[slug]["name"],
            "type": "speedtest_screenshot",
            "title": f"{brand_by_slug[slug]['name']} 2026-08-11 节点测速原始截图",
            "publicUrl": f"/evidence/speedtests/{dest_name}",
            "originalFilename": png.name,
            "sha256": sha256_file(png),
            "dimensions": "1122x1402",
            "testedAt": tested_at,
            "measurementDate": "2026-08-11",
            "timezone": "Asia/Shanghai",
            "protocolDisplayed": proto,
            "toolFamily": tool_family,
            "inManifestV2": in_manifest,
            "dateConfidence": date_conf,
            "dataStatus": "measured",
            "reviewStatus": "review-required",
            "caption": f"测试时间：{tested_at.replace('T', ' ').replace('+08:00', '')}（CST）。本图记录当次测试环境下的节点延迟与吞吐结果，仅代表该时间点和测试线路，不代表长期表现或所有用户体验。",
            "alt": f"{brand_by_slug[slug]['name']} 2026-08-11 节点测速截图，包含节点地区、协议、延迟和速度结果。",
            "limitations": manifest["commonLimitations"] + ([] if in_manifest else ["该图存在于资料包根目录但未登记在 speedtest-manifest.json 中，已作为补充证据纳入审阅。"]),
        }
        evidence_items.append(ev_obj)
        performance_records.append({
            "id": f"{slug}-screenshot-2026-08-11",
            "brandSlug": slug,
            "brandName": brand_by_slug[slug]["name"],
            "recordType": "speedtest_screenshot",
            "date": "2026-08-11",
            "testedAt": tested_at,
            "protocolDisplayed": proto,
            "toolFamily": tool_family,
            "publicUrl": f"/evidence/speedtests/{dest_name}",
            "dataStatus": "measured",
            "reviewStatus": "review-required",
            "source": f"机场测速实测资料包_2026-08-11_发布整理版_V2/{png.name}",
            "limitation": "单日单批次截图快照，不同品牌测试时间与工具版本不完全一致，包含 0B/高延迟节点，不能单独用于跨品牌客观排名或证明AI/流媒体解锁。",
        })

    # Copy & map Guangsuyun 5 JPGs (2026-08-19)
    gsy_jpg_specs = [
        ("photo_2026-08-19_12-13-01.jpg", "gsy-2026-08-19-1-changsha-telecom.jpg", "光速云 2026-08-19 长沙电信 2Gbps 62节点普通测速与解锁图（MiaoKo 主端 4.3.3）", "长沙电信@2Gbps / 6线程 / Shadowsocks / 62节点"),
        ("photo_2026-08-19_12-13-50.jpg", "gsy-2026-08-19-2-guangxi-mobile.jpg", "光速云 2026-08-19 广西移动 2Gbps 62节点普通测速与解锁图（MiaoKo 主端 4.3.3）", "广西移动@2Gbps / 6线程 / Shadowsocks / 62节点"),
        ("photo_2026-08-19_12-13-58.jpg", "gsy-2026-08-19-3-hebei-unicom.jpg", "光速云 2026-08-19 河北联通 2Gbps 62节点普通测速与解锁图（MiaoKo 主端 4.3.3）", "河北联通@2Gbps / 6线程 / Shadowsocks / 62节点"),
        ("photo_2026-08-19_12-18-40.jpg", "gsy-2026-08-19-4-zhuhai-unicom-unlock.jpg", "光速云 2026-08-19 珠海联通 9Gbps 70节点流媒体与AI解锁专项图（MiaoKo 主端 4.3.3）", "珠海联通@9Gbps单线程 / VLESS+AnyTLS / 70节点流媒体&AI测试"),
        ("photo_2026-08-19_12-20-10.jpg", "gsy-2026-08-19-5-zhuhai-unicom-speed.jpg", "光速云 2026-08-19 珠海联通 9Gbps 70节点订阅速度测试图（MiaoKo 主端 4.3.3）", "珠海联通@9Gbps单线程 / VLESS / 70节点订阅速度测试"),
    ]
    for orig, dest, title, cond in gsy_jpg_specs:
        src = GSY_IMG_DIR / orig
        dst = GSY_PUBLIC / dest
        shutil.copy2(src, dst)
        evidence_items.append({
            "id": f"ev-gsy-{dest.split('.')[0]}",
            "brandSlug": "guangsuyun",
            "brandName": "光速云",
            "type": "gsy_unlock_and_speed",
            "title": title,
            "publicUrl": f"/evidence/guangsuyun/{dest}",
            "originalFilename": orig,
            "sha256": sha256_file(src),
            "testedAt": "2026-08-19",
            "measurementDate": "2026-08-19",
            "timezone": "Asia/Shanghai",
            "condition": cond,
            "dataStatus": "measured",
            "reviewStatus": "review-required",
            "caption": f"资料日期：2026-08-19（{cond}）。展示该批次测试环境下的节点延迟、吞吐及流媒体/AI返回状态（含部分失败、仅App或地区受限节点），仅反映当时测点环境，不代表所有时段或地区均一致。",
            "alt": title,
            "limitations": [
                "属于 2026-08-19 单日三网与单线程批次截图，不代表当前实时表现。",
                "流媒体与 AI 解锁结果随平台风控与节点轮换动态变化，图内亦存在部分地区失败或仅支持 App 的记录。",
            ],
        })

    # Write JSON datasets
    def write_json(name: str, obj):
        (DATA_DIR / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")

    write_json("brands.json", brands)
    write_json("plans.json", plans)
    write_json("affiliate-links.json", affiliate_links)
    write_json("price-history.json", price_history)
    write_json("performance.json", performance_records)
    write_json("availability.json", availability_records)
    write_json("evidence.json", evidence_items)
    write_json("risk-events.json", risk_events)

    print(f"Extracted {len(brands)} brands, {len(plans)} plan rows, {len(evidence_items)} evidence images.")
    print("Speedtest screenshots mapped:", sum(1 for b in brands if b["hasSpeedtestScreenshot"]))
    print("Historical brands:", [b["name"] for b in brands if b["operatingStatus"] == "historical"])

if __name__ == "__main__":
    parse_brand_file()
