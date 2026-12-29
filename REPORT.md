# Postfiatd Validator Manifest Evidence Pack

Upstream: postfiatorg/postfiatd
Pinned commit: 0085a1ff885d6a446369cf73a4430f75af22be55
Scope: signature, rotation, revocation, sequence, trust-list application, synthetic model. No Discord.

## Method and limits

harness.py is a deterministic stdlib-only synthetic manifest model (sequence monotonic, revocation terminal, signature token check), not postfiatd execution. Claims map in INDEX.md to citations, exact substrings checked at the pin, and harness cases. Tamper workflow expected to fail.

## Claims

- C01: ManifestCache::applyManifest applies a manifest and returns disposition. Citation src/xrpld/app/misc/detail/Manifest.cpp:390-400; harness case apply_manifest.
- C02: ManifestDisposition distinguishes invalid manifests. Citation src/xrpld/app/misc/detail/Manifest.cpp:390-400; harness case disposition.
- C03: ValidatorList applies validator manifests uncapped from list. Citation src/xrpld/app/misc/detail/ValidatorList.cpp:1130-1140; harness case validator_list_apply.
- C04: Invalid disposition is checked by ValidatorList. Citation src/xrpld/app/misc/detail/ValidatorList.cpp:1130-1140; harness case invalid_disposition.
- C05: Overlay receives manifests via onManifests. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:635-645; harness case overlay_manifests.
- C06: Manifest rate-limit cap policy parameter controls capping. Citation src/xrpld/app/misc/detail/Manifest.cpp:390-400; harness case rate_limit_policy.

## Reproduce

python3 harness.py
python3 verify_upstream.py
sha256sum -c MANIFEST.sha256
