import pytest
from scripts.bootstrap import LABELS, table_rows

def test_bootstrap_labels():
    assert LABELS["town-setup"] == ("A3E4D7", "Planning and setup for new towns deploying Swapatron")

def test_starter_issues():
    rows = table_rows("docs/starter-issues.md", "Also create:")
    assert any(title == "Plan Swapatron setup for second town" for title, _ in rows)
import pytest
from scripts.bootstrap import LABELS, table_rows

def test_bootstrap_labels():
    assert LABELS["town-setup"] == ("A3E4D7", "Planning and setup for new towns deploying Swapatron")

def test_starter_issues():
    rows = table_rows("docs/starter-issues.md", "Also create:")
    assert any(title == "Plan Swapatron setup for second town" for title, _ in rows)
import pytest
from scripts.bootstrap import LABELS, table_rows

def test_bootstrap_labels():
    assert LABELS["town-setup"] == ("A3E4D7", "Planning and setup for new towns deploying Swapatron")

def test_starter_issues():
    rows = table_rows("docs/starter-issues.md", "Also create:")
    assert any(title == "Plan Swapatron setup for second town" for title, _ in rows)
