import os

_DEFAULT_ARTICLE_PATH = os.path.join(os.environ["DIR_DOC"], "vaults")


def read_article_file(path: str):
    path = os.path.join(_DEFAULT_ARTICLE_PATH, path)
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    return content
