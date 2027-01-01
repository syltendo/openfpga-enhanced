# files/

Put shipped files here mirroring the SD card root, for example:

    files/Assets/<platform>/<author.core>/_alternatives/<Game>.json
    files/Assets/<platform>/<author.core>/_alternatives/<Game>.mra
    files/Presets/<author.core>/Interact/<platform>/<author.core>/_alternatives/<Game>.json

Rules: no ROMs, nothing under `common/`, `Cores/`, `Platforms/`, or
`Settings/`; MRAs beside their instance JSON; preset JSON minified.
Delete this README when the real files are in place — the validator
rejects stray files under `files/` that are not listed in the manifest.
