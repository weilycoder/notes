# `run_with_url.py` Guide

`run_with_url.py` replaces `${SITE_URL}` in `mkdocs.yml` with a specified URL before running an MkDocs command. This lets you build or preview the site with the desired `site_url` without changing the repository's main configuration file.

## Usage

Run from the repository root:

```bash
python run_with_url.py COMMAND URL
```

- `COMMAND`: The MkDocs subcommand to run, such as `build` or `serve`.
- `URL`: The full URL to use for `site_url`, such as `https://example.com/`.

Examples:

```bash
python run_with_url.py build https://example.com/
python run_with_url.py serve https://example.com/
```

## How It Works

The script reads `mkdocs.yml` from the current directory, replaces every occurrence of `${SITE_URL}` with the supplied URL, and writes the result to the temporary configuration file `mkdocs.temp.yml`. It then runs:

```bash
python -m mkdocs COMMAND -f mkdocs.temp.yml
```

After the command finishes (including when interrupted with Ctrl+C), the script attempts to delete `mkdocs.temp.yml`. Make sure MkDocs and the project's required plugins and theme are installed in the active Python environment.

## Notes

- Run the script from the repository root, where `mkdocs.yml` is located.
- `mkdocs.temp.yml` is overwritten and deleted when the script exits. Do not store important content in this file before running the script.
- The script invokes the MkDocs command through the system shell, so use a trusted MkDocs subcommand for `COMMAND`.
