import os
import requests
from modules.domain.article import Article
from modules.domain.error import UseCaseError

_BASE_URL = "https://qiita.com/api/v2/items"


def _get_write_token():
    token = os.environ["QIITA_WRITE_TOKEN"]
    if token is None:
        raise UseCaseError("not set token in environment variable!")
    return os.environ["QIITA_WRITE_TOKEN"]


def upload_to_qiita(article: Article):
    write_token = _get_write_token()
    payload = {
        "body": article.body,
        "title": article.title,
        "tags": [
                {"name": tag_name, "versions": []} for tag_name in article.tags
            ],
        "private": article.private,
    }
    resp = requests.post(
        _BASE_URL, json=payload, headers={"Authorization": f"Bearer {write_token}"}
    )
    if resp.status_code != 201:
        raise UseCaseError(resp)
    
    print("success to upload!")
