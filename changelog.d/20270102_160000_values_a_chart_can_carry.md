### Added

- A guide, "Give a chart values it can carry", lists what happens to each kind of value a view hands a chart, and what to convert first: a `timedelta`, a queryset used as axis labels, numpy integers, arrays and `datetime64`, and pandas `NaT` are lost or refused as they are.
