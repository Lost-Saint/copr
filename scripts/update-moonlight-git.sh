#!/usr/bin/env bash
# Pin moonlight-nightly to the latest moonlight-qt master and the submodule
# commits that master points at. Needs gh and jq.
# Usage: scripts/update-moonlight-git.sh [spec]
set -euo pipefail

spec=${1:-moonlight/moonlight-nightly.spec}
test -f "$spec"

# Print the commit pinned by the submodule at <path> in <owner/repo>@<ref>.
submodule() {
    gh api "repos/$1/contents/$3?ref=$2" --jq 'select(.type == "submodule") | .sha'
}

# Set "%global <name> <value>" after checking <value> against <regex>.
set_global() {
    if ! grep -Eqx "$3" <<< "$2"; then
        echo "Unexpected value for $1: '$2'" >&2
        exit 1
    fi
    sed -Ei "s/^%global $1 .*/%global $1 $2/" "$spec"
}

sha='[0-9a-f]{40}'
commit_json=$(gh api repos/moonlight-stream/moonlight-qt/commits/master)
commit=$(jq -r .sha <<< "$commit_json")
git_date=$(date -u -d "$(jq -r .commit.committer.date <<< "$commit_json")" +%Y%m%dT%H%M%SZ)
version=$(gh api "repos/moonlight-stream/moonlight-qt/contents/app/version.txt?ref=$commit" \
    --jq .content | base64 -d | tr -d '\r\n')
common_c=$(submodule moonlight-stream/moonlight-qt "$commit" moonlight-common-c/moonlight-common-c)

set_global commit "$commit" "$sha"
set_global git_date "$git_date" '[0-9]{8}T[0-9]{6}Z'
set_global base_version "${version#v}" '[0-9][0-9A-Za-z.]*'
set_global common_c_commit "$common_c" "$sha"
set_global enet_commit "$(submodule moonlight-stream/moonlight-common-c "$common_c" enet)" "$sha"
set_global nanors_commit "$(submodule moonlight-stream/moonlight-common-c "$common_c" nanors)" "$sha"
set_global qmdnsengine_commit \
    "$(submodule moonlight-stream/moonlight-qt "$commit" qmdnsengine/qmdnsengine)" "$sha"
set_global gamecontrollerdb_commit \
    "$(submodule moonlight-stream/moonlight-qt "$commit" app/SDL_GameControllerDB)" "$sha"
