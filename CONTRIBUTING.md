# Contributing

This is the free-kittens profile page, so there isn't much to contribute to,
but fixes are welcome.

`README.md` is generated. Change `scripts/gen.py` (the layout and text) or
`scripts/tag.py` (the logo), then rebuild it:

```sh
python3 scripts/gen.py
```

Commit messages and pull request titles follow
[Conventional Commits](https://www.conventionalcommits.org):
`<type>(<scope>): <summary>`, for example `docs: add a repo to the release list`.
The `commits` check fails pull requests that don't.
