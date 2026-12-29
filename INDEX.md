# Claim Index

Upstream pin: 0085a1ff885d6a446369cf73a4430f75af22be55
Format: claim | citation | exact source substring checked by verify_upstream.py | harness case

- C01 | src/xrpld/app/misc/detail/Manifest.cpp:390-400 | `applyManifest` | apply_manifest
- C02 | src/xrpld/app/misc/detail/Manifest.cpp:390-400 | `ManifestDisposition` | disposition
- C03 | src/xrpld/app/misc/detail/ValidatorList.cpp:1130-1140 | `validatorManifests_.applyManifest` | validator_list_apply
- C04 | src/xrpld/app/misc/detail/ValidatorList.cpp:1130-1140 | `ManifestDisposition::invalid` | invalid_disposition
- C05 | src/xrpld/overlay/detail/OverlayImpl.cpp:635-645 | `onManifests` | overlay_manifests
- C06 | src/xrpld/app/misc/detail/Manifest.cpp:390-400 | `ManifestRateLimitCapPolicy` | rate_limit_policy

Artifacts: REPORT.md, INDEX.md, harness.py, verify_upstream.py, logs/harness.log, logs/verify.log, logs/clean-rerun.log, logs/tamper.log, MANIFEST.sha256, .github/workflows/evidence.yml, .github/workflows/tamper.yml.
