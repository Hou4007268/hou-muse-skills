# WrongConstant value-identical substitutions (verified in a lint round)

Use only these substitutions. Every one replaces a literal with the constant that holds the same value. Never guess a constant value for a literal that is not listed here.

- Toast duration `0` becomes `Toast.LENGTH_SHORT`, `1` becomes `Toast.LENGTH_LONG`. Fixing these also clears the matching ShowToast findings.
- `setVisibility(0)` becomes `View.VISIBLE`, `setVisibility(8)` becomes `View.GONE`, including ternary forms such as `equals ? 0 : 8`.
- Intent flag `268435456` becomes `Intent.FLAG_ACTIVITY_NEW_TASK`, `1` in a grant context becomes `Intent.FLAG_GRANT_READ_URI_PERMISSION`.
- `MediaRecorder.setAudioSource(1)` becomes `MediaRecorder.AudioSource.MIC`, `setOutputFormat(2)` becomes `MediaRecorder.OutputFormat.MPEG_4`, `setAudioEncoder(3)` becomes `MediaRecorder.AudioEncoder.AAC`.
- `makeMeasureSpec(0, 0)` becomes `MeasureSpec.UNSPECIFIED`.
- `applyDimension(1, ...)` becomes `TypedValue.COMPLEX_UNIT_DIP`.
- `setOrientation(1)` on a LinearLayout becomes `LinearLayout.VERTICAL`.
- `setTypeface(null, 1)` becomes `Typeface.BOLD` and needs `import android.graphics.Typeface`.

In the example project these covered about a hundred lines for a similar number of baseline entries (two lines were listed twice in the baseline). The script `scripts/r2-l1.py` asserts each replacement against the baseline location and the expected pattern before writing it.
