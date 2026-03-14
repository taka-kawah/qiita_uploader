from modules.presentation.args import parse_args
from modules.service.uploader import upload
from modules.domain.error import UseCaseError
import sys


def main():
    try:
        article_with_path = parse_args()
        upload(article_with_path)
    except UseCaseError as e:
        print(e.msg)
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(1)


if __name__ == "__main__":
    main()
