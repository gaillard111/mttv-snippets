"""
Create the Hugging Face dataset girard444/mttv-snippets and push files.
Uses the huggingface_hub Python library with the stored HF token.
"""
import os
import sys

# Set UTF-8 encoding for stdout
sys.stdout.reconfigure(encoding="utf-8") if hasattr(sys.stdout, "reconfigure") else None

from huggingface_hub import HfApi, create_repo, upload_file

HF_REPO = "girard444/mttv-snippets"
LOCAL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

api = HfApi()

try:
    # Create the dataset repo (public)
    create_repo(
        repo_id=HF_REPO,
        repo_type="dataset",
        private=False,
        exist_ok=True,
    )
    print(f"[OK] Dataset '{HF_REPO}' created/verified on Hugging Face")
except Exception as e:
    print(f"[ERROR] Failed to create repo: {e}", file=sys.stderr)
    sys.exit(1)

# Files to upload
files_to_upload = [
    "README.md",
    ".gitignore",
    "snippets/snippet1_mpvr_quorum_routing.py",
    "snippets/snippet2_scs_signature_validation.py",
    "snippets/snippet3_sober_nginx.conf",
]

for filepath in files_to_upload:
    local_path = os.path.join(LOCAL_DIR, filepath)
    if not os.path.exists(local_path):
        print(f"[SKIP] {filepath} not found", file=sys.stderr)
        continue
    try:
        upload_file(
            path_or_fileobj=local_path,
            path_in_repo=filepath,
            repo_id=HF_REPO,
            repo_type="dataset",
        )
        print(f"[OK] Uploaded {filepath}")
    except Exception as e:
        print(f"[ERROR] Failed to upload {filepath}: {e}", file=sys.stderr)
        sys.exit(1)

print()
print(f"[OK] All files uploaded to https://huggingface.co/datasets/{HF_REPO}")
