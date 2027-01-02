# Give a chart values it can carry

pyecharts turns a chart's data into JSON, and the package passes that JSON to the browser unchanged.
Some values a Django view produces arrive as they should. Others are dropped without an error: the
point shows as a gap, or the axis has no labels. Convert those before you hand them to the chart.

| Value | What reaches the chart | Do this first |
|---|---|---|
| `date`, naive `datetime` | ISO 8601 text, `"2026-01-02T10:30:00"` | Nothing |
| Aware `datetime`, pandas `Timestamp` | ISO 8601 text with its offset, `"2026-01-02T10:30:00+01:00"` | Nothing. The offset is the one the value carries, so convert it to the zone you want shown first |
| `Decimal` | A number | Nothing |
| `None`, `float("nan")` | A gap | Nothing |
| `timedelta` | A gap: the value is lost | Pass a number, such as `value.total_seconds()` |
| A queryset as axis labels | No labels: the axis is lost | `list(queryset)` |
| A queryset as series values | Carried | Nothing, though `list(queryset)` does no harm |
| numpy integer or boolean, such as `np.int64(3)` | A gap: the value is lost | `value.item()` |
| numpy float, such as `np.float64(2.5)` | A number | Nothing |
| numpy array as series values | Each integer in it is lost | `array.tolist()` |
| numpy array or pandas `Series` as axis labels | `ValueError: Can't use non-native data structures` | `.tolist()` |
| numpy `datetime64` | A gap: the value is lost | `array.tolist()`, which gives `datetime` values |
| pandas `NaT` | The text `"NaT"`, which ECharts cannot read | `None` in its place |
| pandas `NA` | A gap | Nothing |

A pandas `DataFrame` column is a `Series`, so `df["revenue"].tolist()` is the form to pass.

```python
from pyecharts.charts import Bar


def durations_chart(tasks):
    names = list(tasks.values_list("name", flat=True))
    minutes = [task.duration.total_seconds() / 60 for task in tasks]
    return Bar().add_xaxis(names).add_yaxis("Minutes", minutes)
```

These are pyecharts' rules, not this package's, so a later pyecharts release may change them. The
package's tests check every row of this table against the installed pyecharts, so a change shows up
as a failing test here first.
