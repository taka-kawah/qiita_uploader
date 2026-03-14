from dataclasses import dataclass


@dataclass
class Article:
    title: str
    body: str
    tags: list[str]
    private: bool


@dataclass
class ArticleWithPath:
    title: str
    path: str
    tags: list[str]
    private: bool
