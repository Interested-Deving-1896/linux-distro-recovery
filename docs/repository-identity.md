# Repository identity and compatibility policy

## Canonical identity

The canonical repository is [Interested-Deving-1896/linux-distro-recovery](https://github.com/Interested-Deving-1896/linux-distro-recovery).

The former `penguins-recovery` name is retained only as a legacy compatibility identifier where changing it could break an installed command, an existing script, a temporary-work path, or historical provenance. It is not the canonical repository slug.

The machine-readable policy is `config/repository-identity.json`.

## Reuse of FSA identity reconciliation

This repository follows the deterministic, explicit-identity approach used by FSA:

- FSA's `scripts/includes/fsa-node-identity.sh` demonstrates explicit canonical identity and environment-aware classification.
- FSA's `scripts/reconcile-org-refs.sh` demonstrates scoped reference inventories, exclusion rules, dry-run behavior, and avoiding writes to downstream mirrors.
- FSA's `scripts/reconcile-identity-assets.sh` is specifically a branding-asset selector, not a repository-slug renamer; it is not invoked here.

These are reusable patterns and components, not permission to run FSA's cross-repository or mirror mutation workflows from this project. This repository's identity audit is local, read-only, deterministic, and policy-driven.

## Classification rules

| Class | Treatment |
|---|---|
| Canonical repository URL / clone URL | Must use `Interested-Deving-1896/linux-distro-recovery`. |
| Legacy CLI, package, profile, hostname, service, and artifact identifiers | Preserve the `penguins-recovery` product identity where it is part of installed interfaces or emitted artifacts; any coordinated rebrand requires a separate migration. |
| Temporary path `/tmp/penguins-recovery-work` | Preserve until every producer/consumer and cleanup path is migrated together. |
| `penguins-eggs` | External upstream integration identity; never rewrite as this repository. |
| Historical references and provenance | Retain where they describe actual history; label as historical. |
| OSP/OOC mirror destinations | Both legacy-slug repositories were verified to exist publicly; preserve their current slugs until the FSA mirror contract and rename sequence are reviewed. No mirror mutation is performed in this change. |

## Audit behavior

Run:

```bash
python3 scripts/audit_repository_identity.py
python3 -m unittest discover -s tests -p 'test_repository_identity.py'
```

The audit scans repository text files for disallowed canonical repository URLs and emits a line-by-line inventory of every remaining `penguins-recovery` occurrence with a path-based classification. It does not rewrite files, infer ownership, rename commands, or modify remote repositories. The inventory is a review aid; source and artifact references classified as `legacy-product-and-artifact-identity` are intentional compatibility/product identifiers, not canonical repository URLs.

## License and provenance remain separate

GitHub repository metadata currently reports `NOASSERTION`, while the repository contains GPLv3 license text. The presence of a license text file does not by itself establish the intended SPDX expression, copyright-holder authority, or the licenses of all bundled components. Keep the metadata and text evidence distinct until a rights-holder/provenance review resolves them.

## Change boundaries

A repository rename, command/service migration, tag rewrite, mirror update, release, signing operation, deployment, or OTA activation requires its own reviewed change and authorization. This policy does not trigger any of those operations.
