import pytest
from pages.home_page import HomePage
from helpers.accessibility import AccessibilityChecker


@pytest.mark.a11y
def test_homepage_accessibility(page, base_url):
    home = HomePage(page, base_url)
    home.load()

    a11y = AccessibilityChecker(page)
    violations = a11y.violations()

    assert violations == [], format_violations(violations)


def format_violations(violations):
    messages = []
    for v in violations:
        messages.append(
            f"\n❌ {v['id']} ({v['impact']})"
            f"\n   Description: {v['description']}"
            f"\n   Help: {v['helpUrl']}"
            f"\n   Nodes affected: {len(v['nodes'])}\n"
        )
    return "\n".join(messages)
