## Setup

```
uv sync
uv run nbstripout --install
```

The second command activates the `*.ipynb` git filter declared in `.gitattributes`,
which strips notebook cell outputs on commit. Run it once per clone — otherwise
output cells in `notebooks/` (which may contain evidence or PII from a local run)
can land in git history unstripped (guardrail #4).
