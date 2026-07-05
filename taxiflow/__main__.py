import logging

from .pipeline import run_pipeline


def main():
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    run_pipeline()


if __name__ == "__main__":
    main()
