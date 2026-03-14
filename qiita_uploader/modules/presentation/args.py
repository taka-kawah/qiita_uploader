import argparse
from modules.domain.article import ArticleWithPath


def parse_args() -> ArticleWithPath:
    parser = argparse.ArgumentParser()
    parser.add_argument("--path")
    parser.add_argument("--title")
    parser.add_argument("--tags")
    parser.add_argument("--private")
    args = parser.parse_args()

    if args.path is None:
        print("type your article path")
        args.path = input()
    if args.title is None:
        print("type your title")
        args.title = input()
    if args.tags is None:
        print("type your tags separated by comma")
        args.tags = input()

    return ArticleWithPath(
        args.title, args.path, args.tags.split(","), args.private == "y"
    )
