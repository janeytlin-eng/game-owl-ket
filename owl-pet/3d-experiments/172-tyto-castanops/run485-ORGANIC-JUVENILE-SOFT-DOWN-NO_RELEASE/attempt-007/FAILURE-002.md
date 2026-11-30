# Run485 attempt-007b — failure 002

The PLY importer issue was not reached on this retry. The new pre-export heart-atlas QC failed immediately with:

`UnboundLocalError: cannot access local variable 'lum' where it is not associated with a value`

Cause: the QC block used the luminance array before the original luminance assignment later in `make_atlas()`.

Correction: calculate luminance immediately after decoding the source RGB array, before the heart-core QC. The image-generation algorithm and geometry parameters are unchanged by this fix. The failure is retained as a separate record; no model was exported and no visual acceptance was claimed.
