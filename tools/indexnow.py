"""IndexNow로 빙·네이버에 새 주소를 알리는 스크립트 (GitHub Actions에서 실행).

- 키 파일: 사이트 루트의 <키>.txt (내용 = 키)
- push: 이번에 바뀐 _posts 글 주소 + 첫 화면 + 글 목록
- workflow_dispatch(all=true): sitemap.xml의 모든 주소
"""
import glob
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

SITE = "https://kankokustep.com"
HOST = "kankokustep.com"
ENDPOINTS = [
    "https://api.indexnow.org/indexnow",          # Bing 등 IndexNow 참여 검색엔진 전체에 공유
    "https://www.bing.com/indexnow",
    "https://searchadvisor.naver.com/indexnow",  # 네이버
]


def find_key():
    for path in glob.glob("*.txt"):
        name = os.path.basename(path)[:-4]
        if re.fullmatch(r"[0-9a-f]{32}", name):
            with open(path, encoding="utf-8") as f:
                if f.read().strip() == name:
                    return name
    sys.exit("IndexNow 키 파일(<키>.txt)을 찾지 못했습니다.")


def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "kankokustep-indexnow"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()


def post_url(path):
    """_posts/2026-12-21-korean-word-spacing.md -> https://kankokustep.com/posts/korean-word-spacing/"""
    m = re.match(r"_posts/\d{4}-\d{2}-\d{2}-(.+)\.(md|markdown|html)$", path)
    return f"{SITE}/posts/{m.group(1)}/" if m else None


def changed_urls():
    before, after = os.environ.get("BEFORE", ""), os.environ.get("AFTER", "HEAD")
    if not before or set(before) == {"0"}:
        rng = [f"{after}~1", after]
    else:
        rng = [before, after]
    out = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=AM", *rng],
        capture_output=True, text=True, check=True,
    ).stdout.split()
    urls = [u for u in (post_url(p) for p in out) if u]
    if urls:
        urls += [f"{SITE}/", f"{SITE}/hajimete/"]
    return urls


def sitemap_urls():
    _, body = fetch(f"{SITE}/sitemap.xml")
    return re.findall(r"<loc>\s*(.*?)\s*</loc>", body.decode("utf-8"))


def wait_live(urls, key):
    """GitHub Pages 배포가 끝나 새 주소와 키 파일이 열릴 때까지 기다립니다 (최대 10분)."""
    targets = [f"{SITE}/{key}.txt"] + urls[:1]
    for _ in range(40):
        try:
            if all(fetch(u)[0] == 200 for u in targets):
                return True
        except (urllib.error.URLError, TimeoutError):
            pass
        time.sleep(15)
    return False


def main():
    key = find_key()
    send_all = os.environ.get("EVENT") == "workflow_dispatch" and os.environ.get("SEND_ALL", "true") != "false"
    urls = sitemap_urls() if send_all else changed_urls()
    urls = list(dict.fromkeys(urls))
    if not urls:
        print("보낼 새 글 주소가 없습니다.")
        return
    print("보낼 주소:", *urls, sep="\n  ")

    if not wait_live(urls, key):
        print("경고: 10분 안에 사이트 배포가 확인되지 않았지만 그대로 보냅니다.")

    payload = json.dumps({
        "host": HOST,
        "key": key,
        "keyLocation": f"{SITE}/{key}.txt",
        "urlList": urls,
    }).encode("utf-8")
    ok = False
    for ep in ENDPOINTS:
        req = urllib.request.Request(
            ep, data=payload, method="POST",
            headers={"Content-Type": "application/json; charset=utf-8",
                     "User-Agent": "kankokustep-indexnow"},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                print(f"{ep} -> {r.status} (성공)")
                ok = True
        except urllib.error.HTTPError as e:
            print(f"{ep} -> {e.code} {e.read()[:200]!r}")
            ok = ok or e.code in (200, 202)
        except urllib.error.URLError as e:
            print(f"{ep} -> 연결 실패: {e}")
    if not ok:
        sys.exit("모든 IndexNow 주소에서 실패했습니다.")


if __name__ == "__main__":
    main()
