import glob
import re
import sys


def find_md_links(md):
    """Returns dict of links in markdown:
    'regular': [foo](some.url)
    'footnotes': [foo][3]

    [3]: some.url
    """
    # https://stackoverflow.com/a/30738268/2755116

    INLINE_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
    FOOTNOTE_LINK_TEXT_RE = re.compile(r"\[([^\]]+)\]\[(\d+)\]")
    FOOTNOTE_LINK_URL_RE = re.compile(r"\[(\d+)\]:\s+(\S+)")

    links = list(INLINE_LINK_RE.findall(md))
    footnote_links = dict(FOOTNOTE_LINK_TEXT_RE.findall(md))
    footnote_urls = dict(FOOTNOTE_LINK_URL_RE.findall(md))

    footnotes_linking = []

    for key in footnote_links.keys():
        footnotes_linking.append(
            (footnote_links[key], footnote_urls[footnote_links[key]])
        )

    return {"regular": links, "footnotes": footnotes_linking}


def replace_md_links(md, f):
    """Replace links url to f(url)"""

    links = find_md_links(md)
    newmd = md

    for r in links["regular"]:
        newmd = newmd.replace(r[1], f(r[1]))

    for r in links["footnotes"]:
        newmd = newmd.replace(r[1], f(r[1]))

    return newmd


def mychange(s, prefix="/static/entrades/", suffix=".md.html"):
    """Change links from tiddlywiki syntax [foo](#something) to [foo](prefix + something + suffix)"""

    if s.startswith("#"):
        return (
            prefix
            + slugify.slugify(urllib.parse.unquote(s.replace("#", "", 1)))
            + suffix
        )
    else:
        return s

def ask_for_new_link(link):
    new_link = input(f"What do you want to replace {link} with?")
    while (
        actually_replace := input(
            f"[y/n] Do you want to replace:\nold => {link} new => \n{new_link}"
        )
    ) != "y":
        new_link = input(f"What do you want to replace {link} with?")
    if actually_replace != 'y':
        return
    return new_link


if __name__ == "__main__":
    replaces = {}
    for __file in glob.glob("*.md"):
        with open(__file, "rw") as f:
            print(f"{__file=}")
            md = f.read()
            f.seek(0)
            links = find_md_links(md)
            for alt_text, link in links["regular"]:
                if "http" in link or "#" in link:
                    continue
                if link in replaces:
                    new_link = replaces[link]
                else:
                    new_link = ask_for_new_link(link)
                if new_link:
                    md.replace(link, new_link)
                    f.write(md)
