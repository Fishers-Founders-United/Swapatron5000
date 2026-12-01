import pytest

def test_bounty_issue_contains_take_this(monkeypatch):
    # Import the module after monkeypatching to ensure the patched function is used
    import importlib
    bs = importlib.import_module("scripts.bootstrap")

    def fake_table_rows(path, heading_hint=None):
        if path == "BOUNTIES.md":
            return [["Bring a friend who makes their first contribution", "1", "idea"]]
        # Return empty list for any other tables to avoid file dependencies
        return []

    monkeypatch.setattr(bs, "table_rows", fake_table_rows)

    issues = bs.build_issues()
    # Ensure the bounty issue is generated
    bounty_issues = [it for it in issues if "Bring a friend" in it["title"]]
    assert bounty_issues, "Bounty issue not generated"

    # Verify the body contains the required phrase
    for it in bounty_issues:
        assert "I'll take this" in it["body"], "Expected phrase not found in bounty body"