import importlib.util
import io
import tarfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "ingest-docs.py"
spec = importlib.util.spec_from_file_location("ingest_docs", SCRIPT)
assert spec and spec.loader
ingest_docs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ingest_docs)


def github_tarball(files):
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
        for name, text in files.items():
            data = text.encode()
            member = tarfile.TarInfo(f"kubeet-labs-ambitwin-docs-0d1eef2/{name}")
            member.size = len(data)
            archive.addfile(member, io.BytesIO(data))
    return buffer.getvalue()


def test_extract_docs_returns_the_repo_root_inside_githubs_wrapper_folder(tmp_path):
    root = ingest_docs.extract_docs(github_tarball({"docs/services/agent.qd": "# Agent"}), tmp_path)

    assert (root / "docs" / "services" / "agent.qd").read_text() == "# Agent"


def test_source_keeps_the_documentation_prefix_citations_and_evals_use(tmp_path):
    page = tmp_path / "docs" / "services" / "agent.qd"

    assert ingest_docs.source_of(page, tmp_path) == "documentation/docs/services/agent.qd"
