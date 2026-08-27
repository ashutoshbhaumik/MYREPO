import base64
import re

import requests

IPV4_REGEX = (
    r"\b(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}"
    r"(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\b"
)
GITHUB_API_URL = (
    "https://api.github.com/repos/ashutoshbhaumik/MYREPO/contents/dummy_ips"
)


def file_text_from_github_api(url):
    response = requests.get(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "ip-counter",
        },
    )
    response.raise_for_status()
    data = response.json()
    return base64.b64decode(data["content"]).decode("utf-8")


def web_scrap_ip(url, regex):
    text = file_text_from_github_api(url)
    ips = re.findall(regex, text)
    final = {}
    for ip in ips:
        if ip in final:
            final[ip] += 1
        else:
            final[ip] = 1
    sorted_ips = sorted(final.items(), key=lambda x: x[1], reverse=True)
    print(sorted_ips)
    return sorted_ips


if __name__ == "__main__":
    web_scrap_ip(GITHUB_API_URL, IPV4_REGEX)
