"""F07《等您先掛》— 颱風夜熱線分流：自動派案，判斷不了的（例如沒有聲音的電話）轉給值班的人。
Storm-night hotline triage: auto-dispatch clear calls, hand ambiguous ones to the human on duty."""
CATS = {"停電": "電力搶修", "淹水": "抽水機調度", "樹倒": "清潔隊", "受困": "消防局"}
SAMPLE = [
    {"t": "02:11", "text": "我們這條巷子停電了"}, {"t": "02:13", "text": "地下室淹水到膝蓋"},
    {"t": "02:15", "text": "路口有樹倒了擋住車道"}, {"t": "02:16", "text": "電梯受困兩個人"},
    {"t": "02:17", "text": ""},  # 沒有聲音 / silence
]


def triage(call):
    text = call["text"].strip()
    for k, unit in CATS.items():
        if k in text:
            return {"route": unit, "to_human": False}
    reason = "沒有聲音" if not text else "無法分類"
    return {"route": "值班人員", "to_human": True, "reason": reason}


def run(brain, calls=SAMPLE):
    res = [{**c, **triage(c)} for c in calls]
    summary = brain.think("hotline_summary", "你是市民熱線的 AI 分流員，用一句話摘要今晚狀況。",
                          "\n".join(f"{r['t']} {r['text'] or '（無聲）'} → {r['route']}" for r in res))
    return {"calls": res, "summary": summary}


def show(out):
    for r in out["calls"]:
        tag = "☎ 轉給人（" + r["reason"] + "）" if r["to_human"] else "→ " + r["route"]
        print(f"{r['t']}  {r['text'] or '……'}  {tag}")
    print("摘要：" + out["summary"])
