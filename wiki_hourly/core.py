from __future__ import annotations

import json
import platform
import shutil
import subprocess
import urllib.parse
import urllib.request
from dataclasses import dataclass


@dataclass(frozen=True)
class Article:
    title: str
    description: str
    url: str


def fetch_random_article(language: str = "ja", timeout: float = 10) -> Article:
    endpoint = f"https://{language}.wikipedia.org/api/rest_v1/page/random/summary"
    request = urllib.request.Request(
        endpoint,
        headers={"User-Agent": "wiki-hourly/0.1 (https://github.com/Jinshin2534/wiki-hourly)"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = json.load(response)

    title = data["title"]
    description = data.get("description") or data.get("extract") or "Wikipediaの記事"
    url = data.get("content_urls", {}).get("desktop", {}).get("page")
    if not url:
        url = f"https://{language}.wikipedia.org/wiki/{urllib.parse.quote(title.replace(' ', '_'))}"
    return Article(title=title, description=description, url=url)


def notify(article: Article, *, dry_run: bool = False) -> None:
    message = f"{article.description}\n{article.url}"
    if dry_run:
        print(f"{article.title}\n{message}")
        return

    system = platform.system()
    if system == "Darwin":
        script = "on run argv\ndisplay notification (item 2 of argv) with title (item 1 of argv)\nend run"
        subprocess.run(["osascript", "-e", script, article.title, message], check=True)
    elif system == "Linux" and shutil.which("notify-send"):
        subprocess.run(["notify-send", article.title, message], check=True)
    elif system == "Windows":
        escaped_title = article.title.replace("'", "''")
        escaped_message = message.replace("'", "''")
        command = (
            "Add-Type -AssemblyName System.Windows.Forms; "
            "$n=New-Object System.Windows.Forms.NotifyIcon; "
            "$n.Icon=[System.Drawing.SystemIcons]::Information; "
            f"$n.BalloonTipTitle='{escaped_title}'; $n.BalloonTipText='{escaped_message}'; "
            "$n.Visible=$true; $n.ShowBalloonTip(10000); Start-Sleep -Seconds 10; $n.Dispose()"
        )
        subprocess.run(["powershell", "-NoProfile", "-Command", command], check=True)
    else:
        print(f"{article.title}\n{message}")
