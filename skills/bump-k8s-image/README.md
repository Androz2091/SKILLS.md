# Bump K8s Image

An agent skill that deploys a freshly built commit the GitOps way: it waits for the Docker build to succeed, finds the manifest that uses the image, and opens a pull request with the new tag. It never merges.

## Install and use

It comes with the `androz2091` plugin, see the [main README](../../README.md#using-a-skill). It is written for the repositories of `Androz2091`, deployed from [Androz2091/k8s-infrastructure](https://github.com/Androz2091/k8s-infrastructure) by Argo CD. For yours, replace the owner, the infrastructure repository and the image address in [SKILL.md](SKILL.md).

Example requests, from the repository you just pushed:

- "Bump the image."
- "Open a PR to k8s-infra."
- "Ship the latest to the cluster."

It needs Claude Code or another agent with a shell, `git` and a signed-in `gh`.

## Contents

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Entry point: which build to take, how to find the manifest, and the branch, commit and pull request conventions |
| [Agent metadata](agents/openai.yaml) | Codex discovery metadata |

## Contributing and license

Available under the [MIT License](LICENSE). The skill is independent of the products mentioned here.
