# Development docs

## Development

Start JupyterLab with the local checkout:

```bash
uv run --with pip --with jupyterlab --with-editable . jupyter lab --notebook-dir=.
```

Build the package or JupyterLite site:

```bash
uv build
uv run --with jupyterlite jupyter lite build
```

## Previewing the docs locally

Build the HTML docs from the repository root:

```powershell
uv run docs/makedocs.py
```
