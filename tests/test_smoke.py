"""Smoke tests for sumo-simulation assets."""

from pathlib import Path


def test_network_files_exist():
    network = Path("network")
    assert (network / "nodes.nod.xml").exists()
    assert (network / "edges.edg.xml").exists()


def test_trip_files_exist():
    trips = sorted(Path("trips").glob("day*.trips.xml"))
    assert len(trips) >= 10


def test_notebooks_exist():
    notebooks = list(Path("notebooks").glob("*.ipynb"))
    assert len(notebooks) >= 3
