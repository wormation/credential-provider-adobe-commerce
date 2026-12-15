# Adobe Commerce credential provider

Data-only Wormation package for PaaS access tokens and Adobe Commerce SaaS
OAuth client credentials. No WASM, application source or tenant values.

Run `python3 build.py` (Python 3.11+) for the unsigned Marketplace bundle
in `dist/`. For a signed deployment use a provider-aware Wormation CLI:

```sh
wormation-server plugin pack --manifest manifest.toml \
  --output adobe-commerce-credentials-1.0.0.wormation-plugin \
  --signing-key /protected/path/to/seed
```

In **Admin settings → Plugins**, upload the package. Choose **Manage
credential types**, approve the types you need and the IMS destination for
OAuth. Under **Credentials**, create a connection labelled **Provider:
adobe-commerce-credentials**. No consumer is needed. Each consumer needs
its own **Manage capabilities → Reuse existing credentials** grant.
Removing the last consumer preserves these accounts. Withdrawing type
approval suspends access; restoring it resumes unrevoked links.

Consumers use `--provider-manifest /path/to/manifest.toml` when packing,
the same signing identity, and this exact `requires_provider` value:

```
adobe-commerce-credentials@1.0.0#60a42d2f5a3285e70f0ea8e8614a8f8f62b143c2bafa814fc98e42ee4dbb3769
```

Use the `wormation-plugin` repository topic for discovery. A matching
`vX.Y.Z` Git tag publishes the unsigned bundle. Never replace a released
contract: bump its version, verify the new pin with `plugin pack`, and
update consumer pins deliberately. Existing accounts stay on their version.
