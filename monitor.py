"""
API Health Monitor
------------------
Monitors a list of API endpoints, logs response times,
detects failures, and generates a health summary report.

Author: Ashish Patel
"""

import json
import time
import logging
import requests
from datetime import datetime
from report import generate_report

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("health_monitor.log"),
        logging.StreamHandler()
    ]
)

def load_config(path="config.json"):
    with open(path, "r") as f:
        return json.load(f)


def check_endpoint(endpoint, slow_threshold_ms):
    name = endpoint["name"]
    url = endpoint["url"]
    method = endpoint.get("method", "GET")
    expected_status = endpoint.get("expected_status", 200)
    timeout = endpoint.get("timeout_seconds", 5)

    result = {
        "name": name,
        "url": url,
        "timestamp": datetime.now().isoformat(),
        "status_code": None,
        "response_ms": None,
        "success": False,
        "slow": False,
        "error": None
    }

    try:
        start = time.time()
        response = requests.request(method, url, timeout=timeout)
        elapsed_ms = round((time.time() - start) * 1000)

        result["status_code"] = response.status_code
        result["response_ms"] = elapsed_ms
        result["success"] = (response.status_code == expected_status)
        result["slow"] = (elapsed_ms > slow_threshold_ms)

        if result["success"]:
            tag = "⚠️  SLOW" if result["slow"] else "✅ "
            logging.info(f"{tag} {name:<30} | {response.status_code} | {elapsed_ms}ms")
        else:
            logging.error(f"❌  {name:<30} | {response.status_code} | FAILED")

    except requests.exceptions.Timeout:
        result["error"] = "Timeout"
        logging.error(f"❌  {name:<30} | TIMEOUT after {timeout}s")

    except requests.exceptions.RequestException as e:
        result["error"] = str(e)
        logging.error(f"❌  {name:<30} | ERROR: {e}")

    return result


def run_monitor():
    config = load_config()
    endpoints = config["endpoints"]
    poll_interval = config.get("poll_interval_seconds", 60)
    slow_threshold = config.get("slow_response_threshold_ms", 1000)

    all_results = []

    logging.info("=" * 60)
    logging.info("  API Health Monitor Started")
    logging.info(f"  Monitoring {len(endpoints)} endpoint(s) every {poll_interval}s")
    logging.info("=" * 60)

    try:
        while True:
            round_results = []
            for endpoint in endpoints:
                result = check_endpoint(endpoint, slow_threshold)
                round_results.append(result)
                all_results.append(result)

            generate_report(all_results)
            time.sleep(poll_interval)

    except KeyboardInterrupt:
        logging.info("\nMonitor stopped. Final report saved.")
        generate_report(all_results, final=True)


if __name__ == "__main__":
    run_monitor()
