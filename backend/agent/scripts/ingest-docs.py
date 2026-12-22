#!/usr/bin/env python3
"""Ingest documentation into the agent knowledge base: mints a short-lived
HS256 token (see backend/agent/AGENTS.md) and POSTs each file to {AGENT_URL}/ingest.

With no argument it downloads the private docs repo using DOCS_REPO_TOKEN from .env,
and skips when that is unset. Arguments are local docs checkouts to read instead."""

import base64
import hashlib
import hmac
import io
import json
import os
import re
import sys
import tarfile
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ENV_PATH = ROOT / ".env"
AGENT_URL = os.environ.get("AGENT_URL", "http://localhost/agent")
READY_TIMEOUT_S = float(os.environ.get("READY_TIMEOUT_MS", 60000)) / 1000
HEALTH_TIMEOUT_S = 5
INGEST_TIMEOUT_S = 120
DOCS_TARBALL_URL = "https://api.github.com/repos/kubeet-labs/ambitwin-docs/tarball/master"
DOWNLOAD_TIMEOUT_S = 60


def load_env():
    out = {}
    for line in ENV_PATH.read_text(encoding="utf-8").split("\n"):
        match = re.match(r"^([A-Z_][A-Z0-9_]*)=(.*)$", line)
        if match:
            out[match.group(1)] = re.sub(r'^"|"$', "", match.group(2))
    return out


def b64url(raw):
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def compact_json(value):
    return json.dumps(value, separators=(",", ":")).encode()


def sign_jwt(payload, secret):
    header = {"alg": "HS256", "typ": "JWT"}
    body = b64url(compact_json(header)) + "." + b64url(compact_json(payload))
    signature = hmac.new(secret.encode(), body.encode(), hashlib.sha256).digest()
    return body + "." + b64url(signature)


# site plumbing, not content: `.function` bodies would only pollute retrieval.
SITE_DIRS = {"config", "components", "style", "scripts"}
# the docs repo's own readme and agent notes describe the repo, not the product
REPO_FILES = {"README.md", "AGENTS.md"}


def walk(directory):
    out = []
    for full in sorted(Path(directory).iterdir()):
        if full.is_dir():
            if full.name not in SITE_DIRS:
                out.extend(walk(full))
        elif (
            not full.name.startswith("_")
            and full.name not in REPO_FILES
            and re.search(r"\.(qd|md|markdown)$", full.name, re.IGNORECASE)
        ):
            out.append(full)
    return out


def extract_docs(archive, destination):
    """Unpack a GitHub tarball into destination; return the repo root GitHub wraps in one folder."""
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tar:
        tar.extractall(destination, filter="data")
    (root,) = Path(destination).iterdir()
    return root


def download_docs(token, destination):
    request = urllib.request.Request(
        DOCS_TARBALL_URL,
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"},
    )
    with urllib.request.urlopen(request, timeout=DOWNLOAD_TIMEOUT_S) as response:
        return extract_docs(response.read(), destination)


def source_of(file, docs_root):
    # the pages lived under documentation/ before the docs repo; citations and evals name them so
    return "documentation/" + Path(file).relative_to(docs_root).as_posix()


def strip_qd_directives(text):
    return re.sub(r"^\.[a-zA-Z_]\w*\s*\{[^}]*\}\s*\n?", "", text, flags=re.MULTILINE)


def wait_for_ready():
    deadline = time.monotonic() + READY_TIMEOUT_S
    last_error = ""
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(
                f"{AGENT_URL}/health", timeout=HEALTH_TIMEOUT_S
            ) as response:
                if 200 <= response.status < 300:
                    return
                last_error = f"HTTP {response.status}"
        except urllib.error.HTTPError as error:
            last_error = f"HTTP {error.code}"
        except Exception as error:
            last_error = str(error)
        time.sleep(1.5)
    raise RuntimeError(
        f"agent did not become ready at {AGENT_URL} within "
        f"{int(READY_TIMEOUT_S * 1000)}ms (last: {last_error})"
    )


def ingest(file, source, token):
    content = strip_qd_directives(Path(file).read_text(encoding="utf-8"))
    payload = json.dumps(
        {
            "source": source,
            "content": content,
            "metadata": {"type": "user_doc", "path": source},
            "permissions": [],
        },
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")
    request = urllib.request.Request(
        f"{AGENT_URL}/ingest",
        data=payload,
        method="POST",
        headers={
            "content-type": "application/json",
            "cookie": f"authentication_token={token}",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=INGEST_TIMEOUT_S) as response:
            return source, response.status, response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as error:
        return source, error.code, error.read().decode("utf-8", "replace")


def main():
    env = load_env()
    secret = env.get("EVAL_JWT_SECRET")
    if not secret:
        print("EVAL_JWT_SECRET not found in .env — run `just stack env` first.", file=sys.stderr)
        sys.exit(1)

    if sys.argv[1:]:
        roots = [Path(d) for d in sys.argv[1:] if Path(d).is_dir()]
    else:
        docs_token = env.get("DOCS_REPO_TOKEN")
        if not docs_token:
            print("DOCS_REPO_TOKEN not set in .env: the docs repo is private, skipping ingestion.")
            return
        print("Downloading kubeet-labs/ambitwin-docs ...")
        roots = [download_docs(docs_token, tempfile.mkdtemp())]

    files = [(f, source_of(f, root)) for root in roots for f in walk(root)]
    if not files:
        print("No .qd/.md files found in:", ", ".join(map(str, roots)), file=sys.stderr)
        sys.exit(1)

    now = int(time.time())
    token = sign_jwt(
        {"sub": "docs-ingester", "roles": [], "domains": [], "iat": now, "exp": now + 600},
        secret,
    )

    print(f"Waiting for agent at {AGENT_URL} ...")
    wait_for_ready()
    print(f"Ingesting {len(files)} file(s) into {AGENT_URL} ...")

    ok = skipped = failed = 0
    for file, source in files:
        try:
            source, status, body = ingest(file, source, token)
            if 200 <= status < 300:
                data = json.loads(body)
                chunks = data.get("chunks")
                if data.get("skipped"):
                    skipped += 1
                else:
                    ok += 1
                mark = "↺" if data.get("skipped") else "✓"
                note = " (already ingested)" if data.get("skipped") else ""
                print(f"  {mark} {source}  chunks={'-' if chunks is None else chunks}{note}")
            else:
                failed += 1
                print(f"  ✗ {source}  HTTP {status}  {body[:200]}")
        except Exception as error:
            failed += 1
            print(f"  ✗ {file}  {error}")

    print(f"\nDone. ingested={ok} unchanged={skipped} failed={failed}")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as error:
        print(error, file=sys.stderr)
        sys.exit(1)
