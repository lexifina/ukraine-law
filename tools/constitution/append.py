"""Add the Resolution of the Verkhovna Rada No. 1427-XII of 24 August 1991 "Про проголошення незалежності України"
with the Act of Declaration of Independence of Ukraine, which the preamble of the Constitution names.

Run from the repository root with standard-library Python 3.9 or later:

    python tools/constitution/append.py --src DIR            # write the folder, check it
    python tools/constitution/append.py --src DIR --commit   # ... and one commit

What it does:

1. Source. The document's page on the Verkhovna Rada's legislation portal (URL), saved in DIR as 1427-12.html if
   absent (gzip-compressed responses are unpacked).
2. Text. Every <p> of the document body (div id="article") is one line, in order; line breaks inside a paragraph
   become spaces and markup is removed. The signature table's paragraphs are kept as lines too. Written to
   zakony/1991/1427-xii-proholoshennia-nezalezhnosti-ukrainy/tekst.md, the repository's form for a document
   without articles, with a README.md in the repository's form.
3. Check: the words of tekst.md, in order, equal the words of the document body ("N/N words").
4. --commit: author the Verkhovna Rada of the Ukrainian SSR, at an address that cannot exist, dated noon (+03:00)
   on 24 August 1991, the day the Act took effect ("Цей акт набирає чинності з моменту його схвалення");
   committer Lexifina, dated now (never before HEAD's committer date).
"""
import argparse, gzip, html, os, re, subprocess, sys, time, urllib.request
from pathlib import Path

URL = "https://zakon.rada.gov.ua/laws/show/1427-12"
OUT = Path("zakony/1991/1427-xii-proholoshennia-nezalezhnosti-ukrainy")
README = """# Про проголошення незалежності України

Законодавство України (Верховна Рада): {url}

| Чинна з (In-force) | Підстава (made by) | Редакція |
| --- | --- | --- |
| 1991-08-24 | Постанова № 1427-XII від 24.08.1991 | ed19910824 |

Постанова Верховної Ради Української РСР з Актом проголошення незалежності України, названим у преамбулі
Конституції України. Rebuilt by `tools/constitution/append.py`.
"""


def flat(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?i)<br\s*/?>", " ", s)))).strip()


def build(src):
    p = Path(src) / "1427-12.html"
    if not p.exists():
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        p.write_bytes(urllib.request.urlopen(req, timeout=60).read())
    raw = p.read_bytes()
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    b = raw.decode("utf-8")
    i = b.index('<div id="article"')
    j = b.index('id="SearchInText"') if 'id="SearchInText"' in b else b.index("Пошук у тексті", i)
    body = b[i:j]
    body = body[:body.rfind("</div>")] if "</div>" in body else body
    lines = [flat(x) for x in re.findall(r"(?s)<p[^>]*>(.*?)</p>", body)]
    lines = [l for l in lines if l]
    if not lines or "АКТ ПРОГОЛОШЕННЯ НЕЗАЛЕЖНОСТІ УКРАЇНИ" not in " ".join(lines):
        sys.exit("document text not found")
    want = re.findall(r"[^\W_]+", flat(re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", body)).lower())
    got = re.findall(r"[^\W_]+", " ".join(lines).lower())
    print("%d/%d words" % (len(got) if got == want else 0, len(want)))
    if got != want:
        sys.exit("mismatch")
    return {"tekst.md": "\n".join(lines) + "\n", "README.md": README.format(url=URL)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--commit", action="store_true")
    a = ap.parse_args()
    files = build(a.src)
    OUT.mkdir(parents=True, exist_ok=True)
    for n, t in files.items():
        (OUT / n).write_bytes(t.encode("utf-8"))
    if not a.commit:
        return
    head = int(subprocess.run(["git", "log", "-1", "--format=%ct"], capture_output=True, text=True).stdout)
    env = dict(os.environ, GIT_AUTHOR_NAME="Верховна Рада Української РСР",
               GIT_AUTHOR_EMAIL="postanova-1427-xii@rada.gov.ua.invalid", GIT_AUTHOR_DATE="1991-08-24T12:00:00+03:00",
               GIT_COMMITTER_DATE="@%d +0000" % max(int(time.time()), head + 1))
    subprocess.run(["git", "add", "--sparse", "--", OUT.as_posix(), "tools/constitution/append.py"], check=True)
    subprocess.run(["git", "-c", "user.name=Lexifina", "-c", "user.email=ukraine-law@lexifina.com", "commit", "-q", "-m",
                    "Про проголошення незалежності України (Постанова № 1427-XII від 24.08.1991)\n\nThe Resolution with "
                    "the Act of Declaration of Independence of Ukraine, named in the preamble of the Constitution; "
                    "official text from the Verkhovna Rada's legislation portal.\n\nIn-force: 1991-08-24\nSource: %s\n"
                    "Kind: law\n" % URL], check=True, env=env)


if __name__ == "__main__":
    main()
