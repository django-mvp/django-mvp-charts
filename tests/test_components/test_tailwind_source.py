"""The Tailwind file a project imports produces every class the component writes."""

import itertools
import os
import re
import shutil
import subprocess
from os.path import relpath
from pathlib import Path

import pytest
from django.apps import apps
from pyecharts.charts import Line

TAILWIND_VERSION = "4.3.2"
DAISYUI_VERSION = "5"
CLASS_SELECTOR = re.compile(r"\.((?:\\.|[^\s\\.,:{}>+~\[\]()])+)")
ESCAPE = re.compile(r"\\([0-9a-fA-F]{1,6}) ?|\\(.)", re.DOTALL)
CLASS_ATTRIBUTE = re.compile(r"""\bclass=(["'])(.*?)\1""", re.DOTALL)
# Written on markup so a script can find it; no stylesheet has a rule for it.
MARKERS = {"sr-only"}

#: Every combination of the arguments that change which classes the component writes.
VARIANTS = [
    dict(
        zip(
            ("height", "aspect_ratio", "caption", "description", "name"),
            values,
            strict=True,
        )
    )
    for values in itertools.product(
        ("", "300px"), ("", "16/9"), ("", "Monthly"), ("", "By month."), ("", "Revenue")
    )
]


def unescaped(match):
    """Return the character a CSS escape stands for."""
    hexadecimal = match.group(1)
    return chr(int(hexadecimal, 16)) if hexadecimal else match.group(2)


def selector_names(stylesheet):
    """Return the class names a stylesheet has a rule for."""
    return {
        ESCAPE.sub(unescaped, escaped) for escaped in CLASS_SELECTOR.findall(stylesheet)
    }


@pytest.fixture(scope="session")
def produced(tmp_path_factory):
    """Build the file the app names with Tailwind and daisyUI, as a project would."""
    config = apps.get_app_config("mvp_charts")
    source = Path(config.path) / config.tailwind_css
    npm = shutil.which("npm")
    if npm is None:
        unavailable = "Node is not installed, and the Tailwind build runs on it"
        if os.environ.get("CI"):
            pytest.fail(unavailable, pytrace=False)
        pytest.skip(unavailable)
    root = tmp_path_factory.mktemp("tailwind")
    install = [
        npm,
        "install",
        "--silent",
        "--no-audit",
        "--no-fund",
        f"tailwindcss@{TAILWIND_VERSION}",
        f"@tailwindcss/cli@{TAILWIND_VERSION}",
        f"daisyui@{DAISYUI_VERSION}",
    ]
    subprocess.run(install, cwd=root, check=True, capture_output=True)  # noqa: S603
    (root / "entry.css").write_text(
        f'@import "tailwindcss" source(none);\n'
        f'@plugin "daisyui";\n'
        f'@import "{relpath(source, root)}";\n',
        encoding="utf-8",
    )
    build = [root / "node_modules" / ".bin" / "tailwindcss", "-i", "entry.css"]
    built = subprocess.run(  # noqa: S603
        [*build, "-o", "out.css"], cwd=root, capture_output=True, text=True, check=False
    )
    assert built.returncode == 0, built.stderr
    return selector_names((root / "out.css").read_text(encoding="utf-8"))


def classes_in(html):
    """Return every class the markup writes."""
    return {
        name
        for match in CLASS_ATTRIBUTE.finditer(html)
        for name in match.group(2).split()
    }


class TestTailwindSource:
    def test_every_class_a_variant_writes_gets_a_rule(self, render, produced):
        chart = Line().add_xaxis(["Jan"]).add_yaxis("Revenue", [12])
        written = set()
        for variant in VARIANTS:
            arguments = " ".join(
                f'{name.replace("_", "-")}="{value}"'
                for name, value in variant.items()
                if value
            )
            html = render(f'<c-chart :chart="chart" id="c" {arguments} />', chart=chart)
            written |= classes_in(html)

        assert "h-full" in written
        missing = sorted(name for name in written - MARKERS if name not in produced)
        assert not missing, f"The component writes classes with no rule: {missing}"
