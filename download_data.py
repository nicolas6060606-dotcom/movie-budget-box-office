"""Fetch and verify the original TMDB movie CSV used by the notebook."""

from hashlib import sha256
from io import BytesIO
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen
from zipfile import BadZipFile, ZipFile


DATASET_PAGE = "https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata"
DOWNLOAD_URL = (
    "https://www.kaggle.com/api/v1/datasets/download/"
    "tmdb/tmdb-movie-metadata?datasetVersionNumber=2"
)
MOVIE_CSV = "tmdb_5000_movies.csv"
CSV_SHA256 = "1e0584a8dd374120e4ed4f2b81f0d2bd0eb95a554708e4a350d00ed5c46d2825"
DATA_PATH = Path(__file__).resolve().parent / "data" / "raw" / MOVIE_CSV


def verify_snapshot(contents):
    """Stop if a different CSV would change the published results."""
    actual = sha256(contents).hexdigest()
    if actual != CSV_SHA256:
        raise ValueError(f"Expected CSV SHA-256 {CSV_SHA256}; received {actual}.")


def main():
    if DATA_PATH.is_file():
        verify_snapshot(DATA_PATH.read_bytes())
        print(f"Verified existing CSV: {DATA_PATH}")
        return

    request = Request(DOWNLOAD_URL, headers={"User-Agent": "Python film-budget study"})
    with urlopen(request, timeout=60) as response:
        archive_bytes = response.read()
    with ZipFile(BytesIO(archive_bytes)) as archive:
        contents = archive.read(MOVIE_CSV)

    verify_snapshot(contents)
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    temporary = DATA_PATH.with_suffix(".csv.part")
    temporary.write_bytes(contents)
    temporary.replace(DATA_PATH)
    print(f"Downloaded and verified: {DATA_PATH}")


if __name__ == "__main__":
    try:
        main()
    except (URLError, OSError, BadZipFile, KeyError, ValueError) as error:
        raise SystemExit(
            f"Data setup failed: {error}\n"
            f"Download TMDB 5000 Movie Dataset version 2 from {DATASET_PAGE}. "
            f"Extract {MOVIE_CSV} to data/raw/ and rerun this script."
        ) from error
