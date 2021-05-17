"""Store behavior smoke tests."""

from pathlib import Path

from solograph.idea import Idea
from solograph.store import SoloGraphStore


def test_store_appends_and_reads(tmp_path: Path):
    journal = tmp_path / "ideas.json"
    store = SoloGraphStore(journal)
    store.write([])

    idea = Idea(title="Polish CLI", area="tool")
    store.append(idea)

    recovered = store.read()
    assert len(recovered) == 1
    assert recovered[0].title == idea.title
