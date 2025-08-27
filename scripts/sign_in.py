import os
import sys
import json
from typing import Dict

import requests


def get_required_env(name: str) -> str:
    value = os.getenv(name)
    if value is None or value == "":
        print(f"Missing required environment variable: {name}", file=sys.stderr)
        sys.exit(2)
    return value


def is_truthy(value: str | None) -> bool:
    return str(value or "").lower() in {"1", "true", "yes", "y", "on"}


def build_headers(new_api_user: str) -> Dict[str, str]:
    return {
        "accept": "application/json, text/plain, */*",
        "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
        "cache-control": "no-store",
        "new-api-user": new_api_user,
        "origin": "https://anyrouter.top",
        "priority": "u=1, i",
        "referer": "https://anyrouter.top/console",
        "sec-ch-ua": '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/139.0.0.0 Safari/537.36"
        ),
    }


def main() -> int:
    dry_run = is_truthy(os.getenv("DRY_RUN"))
    debug = is_truthy(os.getenv("DEBUG"))

    target_url = "https://anyrouter.top/api/user/sign_in"

    new_api_user = os.getenv("NEW_API_USER", "65830")

    if dry_run:
        session_cookie = os.getenv("SESSION", "<unset>")
        acw_tc = os.getenv("ACW_TC", "<unset>")
        cdn_sec_tc = os.getenv("CDN_SEC_TC", "<unset>")
        acw_sc_v2 = os.getenv("ACW_SC_V2", "<unset>")
    else:
        session_cookie = get_required_env("SESSION")
        acw_tc = get_required_env("ACW_TC")
        cdn_sec_tc = get_required_env("CDN_SEC_TC")
        acw_sc_v2 = get_required_env("ACW_SC_V2")

    headers = build_headers(new_api_user)

    session = requests.Session()
    session.headers.update(headers)
    session.cookies.update(
        {
            "session": session_cookie,
            "acw_tc": acw_tc,
            "cdn_sec_tc": cdn_sec_tc,
            "acw_sc__v2": acw_sc_v2,
        }
    )

    if dry_run:
        print("DRY_RUN is enabled. No request will be sent.")
        print("Prepared headers:")
        print(json.dumps(headers, ensure_ascii=False, indent=2))
        print("Prepared cookie keys:", ", ".join(session.cookies.keys()))
        return 0

    if debug:
        print("Sending request to:", target_url)

    try:
        response = session.post(target_url, data=None, timeout=30)
    except requests.RequestException as exc:
        print(f"Request failed: {exc}", file=sys.stderr)
        return 1

    status_code = response.status_code
    print(f"HTTP {status_code}")

    content_type = response.headers.get("content-type", "")
    try:
        if "application/json" in content_type:
            print(json.dumps(response.json(), ensure_ascii=False, indent=2))
        else:
            print(response.text[:2000])
    except Exception:
        print(response.text[:2000])

    return 0 if status_code < 400 else 1


if __name__ == "__main__":
    sys.exit(main())

