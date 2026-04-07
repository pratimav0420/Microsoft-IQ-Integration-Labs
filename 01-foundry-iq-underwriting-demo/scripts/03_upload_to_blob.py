import os
import pathlib
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient

load_dotenv(override=True)

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
SUB_DIR = ROOT / "submissions"

STORAGE_ACCOUNT = os.environ["STORAGE_ACCOUNT"]
CONTAINER = os.environ.get("CONTAINER", "kbdocs")


def iter_files(folder: pathlib.Path):
    for p in folder.rglob("*"):
        if p.is_file():
            yield p


def main():
    cred = DefaultAzureCredential()
    url = f"https://{STORAGE_ACCOUNT}.blob.core.windows.net"
    
    try:
        bsc = BlobServiceClient(account_url=url, credential=cred)
        cc = bsc.get_container_client(CONTAINER)
        
        # Check if container exists, create if not
        try:
            cc.get_container_properties()
            print(f"Using existing container: {CONTAINER}")
        except Exception:
            print(f"Container '{CONTAINER}' not found, creating...")
            cc.create_container()
            print(f"Created container: {CONTAINER}")

        upload_count = 0
        for folder in [DOCS_DIR, SUB_DIR]:
            if not folder.exists():
                print(f"Warning: Folder {folder} does not exist, skipping...")
                continue
                
            for p in iter_files(folder):
                rel = p.relative_to(ROOT).as_posix()
                print(f"Uploading {rel}")
                try:
                    cc.upload_blob(name=rel, data=p.read_bytes(), overwrite=True)
                    upload_count += 1
                except Exception as e:
                    print(f"Failed to upload {rel}: {e}")

        print(f"Done uploading. {upload_count} files uploaded successfully.")
        
    except Exception as e:
        print(f"Error connecting to storage account '{STORAGE_ACCOUNT}': {e}")
        print("\nTroubleshooting tips:")
        print("1. Ensure you're logged in with Azure CLI: az login")
        print("2. Check if the storage account name is correct in .env")
        print("3. Verify your account has 'Storage Blob Data Contributor' permissions")
        print("4. Make sure the storage account exists in your Azure subscription")


if __name__ == "__main__":
    main()
