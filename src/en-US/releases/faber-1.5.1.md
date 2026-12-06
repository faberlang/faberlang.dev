+++
title = "Faber 1.5.1"
description = "Release notes and install details for Faber 1.5.1."
section = "releases"
order = 40
sources = []
+++

| Field | Value |
|---|---|
| **Product** | Faber |
| **Version** | 1.5.1 |
| **Tag** | `faber-v1.5.1` |
| **GitHub** | [faber-v1.5.1](https://github.com/faberlang/releases/releases/tag/faber-v1.5.1) |
| **Published** | 2026-08-10 |
| **License** | MIT |

## Install this version {#install}

Pinned download for **Faber 1.5.1**. For the current release, use [Start](/start/) instead.

| Platform | Archive | Size | Checksum |
|---|---|---|---|
| **macOS arm64** | [faber-v1.5.1-aarch64-apple-darwin.tar.gz](https://github.com/faberlang/releases/releases/download/faber-v1.5.1/faber-v1.5.1-aarch64-apple-darwin.tar.gz) | 9.6 MB | [sha256](https://github.com/faberlang/releases/releases/download/faber-v1.5.1/faber-v1.5.1-aarch64-apple-darwin.tar.gz.sha256) |

```bash
curl -fsSL -o faber.tgz \
  https://github.com/faberlang/releases/releases/download/faber-v1.5.1/faber-v1.5.1-aarch64-apple-darwin.tar.gz
tar -xzf faber.tgz
# The archive ships bin/ and share/; keep them together so the
# reader packs resolve beside the binary.
sudo mv bin/faber /usr/local/bin/faber
sudo mv share/faber /usr/local/share/faber
faber --version
```

## Release notes {#notes}

Patch release: language packs ship beside the binary (packaging fix); consumer smoke-test gate added; supersedes 1.5.0.

---

[All releases](/releases/) · [Start](/start/)
