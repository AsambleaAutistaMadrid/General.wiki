import glob
import re
import sys

CATEGORIES = ["Interno", "Recurso", "Articulo"]
CATEGORIES_NUMBERED = "\n".join(
    [f"{i} => {cat}" for i, cat in enumerate(CATEGORIES)]
)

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


def select_link(link):
    if literal_link := input("insert whole link [Enter for NO]"):
        return literal_link
    print("Select from the list: \n", CATEGORIES_NUMBERED)
    category_index = int(input("Insert a number:"))
    try:
        category = CATEGORIES[category_index]
    except Exception as e:
        print(e)
    return f"./{category}:-{link}"


def ask_for_new_link(link):
    new_link = select_link(link)
    while (
        actually_replace := input(
            f"Do you want to replace:\nold => {link}\nnew => {new_link} [y/n]:"
        )
    ) != "y":
        new_link = select_link(link)
    if actually_replace != "y":
        return
    return new_link


if __name__ == "__main__":
    replaces = {}
    for __file in glob.glob("*.md"):
        with open(__file, "r+") as f:
            print(f"{__file=}")
            md = f.read()
            links = find_md_links(md)
            for alt_text, link in links["regular"]:
                if "http" in link or "#" == link[0]:
                    print("Skipped", link)
                    continue
                if link in replaces:
                    new_link = replaces[link]
                elif input(f"Skip {link} [y/n]") == "y":
                    continue
                elif input("breakpoint [y/n]") == "y":
                    breakpoint()
                elif link.startswith('./') and ':' in link:
                    new_link = link[2:].replace(":", "%3A")
                    print(f"fixed bad {link=} with\n{new_link=}")
                else:
                    print(f"{link=} is being processed")
                    new_link = ask_for_new_link(link)
                    replaces[link] = new_link
                if new_link:
                    md = md.replace(link, new_link)
                    f.seek(0)
                    f.writelines(md)
