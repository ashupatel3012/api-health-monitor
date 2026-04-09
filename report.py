"""
Report Generator
----------------
Produces a JSON and text summary from health check results.
"""

import json
from datetime import datetime
from collections import defaultdict


def generate_report(results, final=False):
    if not results:
        return

    summary = defaultdict(lambda: {"checks": 0, "failures": 0, "slow": 0, "total_ms": 0})

    for r in results:
        name = r["name"]
        summary[name]["checks"] += 1
        if not r["success"]:
            summary[name]["failures"] += 1
        if r["slow"]:
            summary[name]["slow"] += 1
        if r["response_ms"]:
            summary[name]["total_ms"] += r["response_ms"]

    report = {
        "report_generated": datetime.now().isoformat(),
        "final": final,
        "endpoints": []
    }

    for name, stats in summary.items():
        checks = stats["checks"]
        failures = stats["failures"]
        uptime = round(((checks - failures) / checks) * 100, 2) if checks > 0 else 0
        avg_ms = round(stats["total_ms"] / checks) if checks > 0 else 0

        report["endpoints"].append({
            "name": name,
            "total_checks": checks,
            "failures": failures,
            "slow_responses": stats["slow"],
            "uptime_percent": uptime,
            "avg_response_ms": avg_ms
        })

    report_path = "health_report.json"
    with open(report_path, "w") as f:
        json.dump(report, f, indent=2)

    text_path = "health_report.txt"
    with open(text_path, "w") as f:
        f.write(f"API Health Report — {report['report_generated']}\n")
        f.write("=" * 60 + "\n")
        for ep in report["endpoints"]:
            f.write(f"\nEndpoint : {ep['name']}\n")
            f.write(f"  Uptime : {ep['uptime_percent']}%\n")
            f.write(f"  Avg RT : {ep['avg_response_ms']}ms\n")
            f.write(f"  Checks : {ep['total_checks']}\n")
            f.write(f"  Fails  : {ep['failures']}\n")
            f.write(f"  Slow   : {ep['slow_responses']}\n")
        f.write("\n" + "=" * 60 + "\n")
