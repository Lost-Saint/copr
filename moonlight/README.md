# Moonlight nightly

Builds the `master` branch of
[moonlight-stream/moonlight-qt](https://github.com/moonlight-stream/moonlight-qt)
from source, published to the `myriad-sun/lazarus` COPR. It conflicts with
Fedora's `moonlight` package, since both install `/usr/bin/moonlight`.

GitHub archives leave out Git submodules, so `moonlight-nightly.spec` pins the
upstream commit and each submodule commit (recursively) as separate sources,
and `%prep` unpacks them into place.

## Updates

The `update moonlight git snapshot` workflow runs daily. It runs
`scripts/update-moonlight-git.sh`, which looks up the latest `master` commit and
the submodule commits it points at, and commits the spec when they change. That
commit then triggers the COPR build.

To update by hand:

```bash
scripts/update-moonlight-git.sh   # needs gh and jq
```
