"""Basic tests for EcoGraph graph utilities."""

import pytest

from ecograph.graph import build_graph


def test_build_graph_not_implemented():
    with pytest.raises(NotImplementedError):
        build_graph([], [])
