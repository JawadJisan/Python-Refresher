from pyrefresh_testing import load_exercise

ex = load_exercise(__file__, "ex02_parse_repos")

RAW = [
    {
        "name": "ai-notes",
        "stargazers_count": 12,
        "language": "Python",
        "archived": False,
        "owner": {"login": "jawad"},
        "license": {"spdx_id": "MIT"},
    },
    {
        "name": "old-site",
        "stargazers_count": 99,
        "language": "JavaScript",
        "archived": True,
        "owner": {"login": "jawad"},
        "license": None,
    },
    {"name": "dotfiles", "stargazers_count": 12, "language": None, "owner": {"login": "jawad"}},
    {"stargazers_count": 5, "owner": {"login": "ghost"}},
    {"name": "rag-demo", "stargazers_count": 40, "owner": {"login": "jawad"}, "license": None},
]


def test_parse_repos():
    assert ex.parse_repos(RAW) == [
        ex.Repo("rag-demo", 40, "jawad", "unknown", None),
        ex.Repo("ai-notes", 12, "jawad", "Python", "MIT"),
        ex.Repo("dotfiles", 12, "jawad", "unknown", None),
    ]


def test_empty():
    assert ex.parse_repos([]) == []
