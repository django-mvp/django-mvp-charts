# Make a chart accessible

A chart is drawn into a canvas, so a screen reader sees nothing unless you give it text. The
component takes three attributes for that. None is required, and none is generated.

| Attribute | Who sees it | Use it for |
|---|---|---|
| `name` | Screen readers. Sets `role="img"` and `aria-label` on the drawing surface. | What the chart is called. |
| `description` | Screen readers only. Hidden with `sr-only`. | What the chart shows, in words, as a replacement for the picture. |
| `caption` | Everyone. A `<figcaption>` below the chart. | The unit, the denominator, the date of the figures. |

```html+django
<c-chart :chart="scores" id="scores" height="320px"
         name="Scores"
         caption="Usually 6 out of 10."
         description="Scores from 1 to 10, peaking at 6, with most between 4 and 8." />
```

A screen reader reads the caption first and then the description. Give a `name` and a
`description` whenever a chart is more than decoration. Without them nothing on the page says what
the chart shows.

## Do not rely on colour

A reader who cannot tell two colours apart needs a second cue. ECharts can draw each series with a
pattern as well as a colour, and a line series can differ in dash style. Set either where you build
the chart. See
[Patterns as well as colour](https://github.com/django-mvp/django-mvp-charts#patterns-as-well-as-colour).

## Keep ECharts' own description off

When a chart turns ECharts' `aria` option on without `"label": {"enabled": False}`, ECharts writes a
description of its own and uses it in place of your `name`. The package does not step in, because
the chart asked for it. Leave the generated description off so the text you wrote is what a reader
hears.
