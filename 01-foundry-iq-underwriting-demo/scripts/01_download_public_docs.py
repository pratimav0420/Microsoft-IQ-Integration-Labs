import pathlib
import requests

OUT_DIR = pathlib.Path(__file__).resolve().parents[1] / "docs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

DOCS = [
    # OSHA Small Business Safety and Health Handbook (PDF)
    {
        "name": "osha_small_business_handbook.pdf",
        "url": "https://www.osha.gov/sites/default/files/publications/small-business.pdf",
    },
    # FEMA NFIP Flood Insurance Manual section (How to Write - PDF)
    {
        "name": "fema_fim_how_to_write_apr2021.pdf",
        "url": "https://www.fema.gov/sites/default/files/documents/fema_fim-3-how-to-write_apr2021.pdf",
    },
    # WCIRB California Basic Underwriting Manual (PDF)
    {
        "name": "wcirb_ca_basic_underwriting_manual_2024_09.pdf",
        "url": "https://www.wcirb.com/sites/default/files/2024-06/2024-09_bum-final.pdf",
    },
    # PCRB Pennsylvania Basic Manual (PDF)
    {
        "name": "pcrb_pa_basic_manual_2025_04_01.pdf",
        "url": "https://www.pcrb.com/media/5lqh3pzb/pa-basic-manual-040125.pdf",
    },
]


def download(url: str) -> bytes:
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    return r.content


def main():
    for d in DOCS:
        path = OUT_DIR / d["name"]
        print(f"Downloading {d['url']} -> {path}")
        try:
            path.write_bytes(download(d["url"]))
            print(f"✓ Successfully downloaded {d['name']}")
        except requests.exceptions.RequestException as e:
            print(f"✗ Failed to download {d['name']}: {e}")
            continue
    print("Done.")


if __name__ == "__main__":
    main()
