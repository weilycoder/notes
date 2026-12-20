"""Build one Zensical site with its own URL and output directory."""

import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def replace_setting(config: str, key: str, value: str) -> str:
    pattern = rf"^{re.escape(key)}\s*=\s*\"[^\"\n]*\"\s*$"
    config, count = re.subn(
        pattern,
        f"{key} = {json.dumps(value)}",
        config,
        flags=re.MULTILINE,
    )
    if count != 1:
        raise ValueError(f"Expected exactly one {key} setting, found {count}")
    return config


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="Canonical URL including the trailing slash")
    parser.add_argument("output", help="Site directory relative to the project root")
    args = parser.parse_args()

    if not args.url.startswith("https://") or not args.url.endswith("/"):
        parser.error("url must be an HTTPS URL ending in /")
    output = Path(args.output)
    if output.is_absolute() or ".." in output.parts or output.parts[:1] != ("site",):
        parser.error("output must be a path under site/ without '..'")

    config = (ROOT / "zensical.toml").read_text(encoding="utf-8")
    config = replace_setting(config, "site_url", args.url)
    config = replace_setting(config, "site_dir", output.as_posix())

    # The config stays at the project root so relative docs_dir and site_dir resolve
    # exactly as they do for zensical.toml. The temporary config is always removed.
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        suffix=".toml",
        prefix=".zensical-",
        dir=ROOT,
        delete=False,
    ) as temporary:
        temporary.write(config)
        config_path = Path(temporary.name)
    try:
        subprocess.run(
            ["zensical", "build", "--clean", "-f", str(config_path)],
            cwd=ROOT,
            check=True,
        )
    finally:
        config_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
