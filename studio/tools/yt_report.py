"""48 h / 7 day stats per video -> appends to studio/ANALYTICS.md.  python tools/yt_report.py <videoId> [label]"""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_api as y
AN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ANALYTICS.md")

def report(vid, label=""):
    v = y.video(vid, "snippet,contentDetails,statistics"); pub = v["snippet"]["publishedAt"][:10]
    today = datetime.date.today().isoformat()
    base = dict(ids="channel==MINE", startDate=pub, endDate=today, filters=f"video=={vid}")
    a = y.analytics(metrics="views,engagedViews,averageViewPercentage,averageViewDuration", **base)
    row = a.get("rows", [[0, 0, 0, 0]])[0]
    views, eng, avp, avd = row
    rr = y.analytics(metrics="audienceWatchRatio,relativeRetentionPerformance", dimensions="elapsedVideoTimeRatio", **base).get("rows", [])
    pick = {round(r[0], 2): r for r in rr}
    def at(x):
        k = min(pick, key=lambda z: abs(z - x)) if pick else None
        return f"{pick[k][1]:.2f}/{pick[k][2]:.2f}" if k is not None else "-"
    ts = y.analytics(metrics="views", dimensions="insightTrafficSourceType", sort="-views", **base).get("rows", [])
    src = ", ".join(f"{r[0]}:{r[1]}" for r in ts[:3])
    line = (f"| {today} | {label} | {vid} | {v['snippet']['title'][:40]} | {views} | {eng} | {eng / views if views else 0:.2f} | {avp:.1f}% | "
            f"{at(.1)} | {at(.3)} | {at(.5)} | {at(.9)} | {src} |")
    if not os.path.exists(AN):
        open(AN, "w").write("# Analytics log\n\nwatch ratio / relative retention at 10/30/50/90%.\n\n| date | label | id | title | views | engaged | stayed | avg viewed | 10% | 30% | 50% | 90% | top sources |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")
    open(AN, "a").write(line + "\n"); print(line)

if __name__ == "__main__":
    report(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "")
