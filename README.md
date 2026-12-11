# Speedtest Repeatability Audit

Created and owned by Shoukhin.

Evaluate repeated speed measurements for consistency using median absolute deviation and explicit relative spread thresholds.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "samples_bps": [
    100000000,
    102000000,
    99000000,
    101000000,
    98000000
  ],
  "minimum_samples": 5,
  "max_mad_basis_points": 300
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Basis points represent one hundredth of a percent. Exact rational values use numerator and denominator. Exit 0 means repeatability gate passed, 1 means insufficient samples or gate did not pass, 2 means invalid input.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Array of nonnegative integer speed readings in bits per second, a minimum sample count, and a maximum permitted median absolute deviation in basis points of the median. |
| Output | Exact rational median, median absolute deviation and relative dispersion, minimum/maximum, sample sufficiency, zero-median state and pass/fail repeatability result. |
| Limitations | Offline descriptive repeatability gate, not a statistical confidence interval, outlier detector, accuracy guarantee or live benchmark. Median absolute deviation can be zero despite a minority of extreme observations. Zero median cannot produce a relative spread score. |

Use synthetic or authorized inputs. Read the source and examples before integrating. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Speedtest #Benchmark #Statistics #Repeatability #NetworkPerformance #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
