from modules.domain.article import Article, ArticleWithPath
from modules.repo.md_file import read_article_file
from modules.repo.qiita import upload_to_qiita


def upload(article_with_path: ArticleWithPath):
    body = read_article_file(article_with_path.path)
    article = Article(
        article_with_path.title, body, article_with_path.tags, article_with_path.private
    )
    upload_to_qiita(article)
