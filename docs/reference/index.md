# Reference

## `<c-chart>`

One component, in `mvp_charts/templates/cotton/chart.html`. It writes the figure, its accessible
text and the chart's options. It names seven attributes and nothing about the chart itself.

| Attribute | Required | What it does |
|---|---|---|
| `:chart` | Yes | The pyecharts chart to draw. Written with a colon, because it is a Python value. |
| `id` | Yes | The figure's id. The caption and the description are tied to it. Never generated. |
| `height` | No | A CSS height for the chart. |
| `aspect-ratio` | No | The chart's shape, such as `16/9`, instead of a height. Ignored when `height` is given. |
| `name` | No | The drawing surface's accessible name: `role="img"` and `aria-label`. |
| `caption` | No | A `<figcaption>` under the chart, also read out with it. |
| `description` | No | Hidden text alternative, read after the caption. |

Guides: [Size a chart](../developer/how-to/size-a-chart.md), [Make a chart accessible](../developer/how-to/make-a-chart-accessible.md).

### The markup it writes

| Element | Attribute | Meaning |
|---|---|---|
| `<figure>` | `data-mvp-chart` | Marks a chart for the module. |
| `<figure>` | `data-mvp-chart-renderer` | `canvas` or `svg`, from the chart's init options. |
| `<figure>` | `data-mvp-chart-drawn` | Set by the module once the figure is drawn. |
| the box | `data-mvp-chart-placeholder` | The spinner. Removed when the chart is drawn. |
| the box | `data-mvp-chart-surface` | The element ECharts draws into. |
| `<script type="application/json">` | `data-mvp-chart-options` | The chart's options. |

## Template tag `chart_options`

```
{% load mvp_charts %}
{% chart_options chart %}
```

Writes a chart's options as JSON safe inside a `<script>` element: `<`, `>` and `&` are escaped so
data cannot end the element early. The component calls it, and a template rarely does.

It raises `ValueError` for a chart that carries a JavaScript callback (`JsCode`), naming the option
it sits on.

## Browser module

`mvp_charts/js/mvp-charts.js` needs `window.echarts`, and has no dependency of its own. It is safe to
evaluate twice.

| Name | What it is |
|---|---|
| `window.mvpCharts.draw(root)` | Draws every undrawn `[data-mvp-chart]` figure inside `root`, or in the document without one. See [Draw a chart that arrives later](../developer/how-to/draw-a-chart-that-arrives-later.md). |
| `mvp-chart:drawn` | Event on the figure, bubbling, once the chart is drawn. `event.detail.chart` is the ECharts instance. See [Change a chart from JavaScript](../developer/how-to/change-a-chart-from-javascript.md). |

Failures go to the console. See [Fix a chart that does not draw](../developer/how-to/fix-a-chart-that-does-not-draw.md).

## Configuration

The package has no Django settings.

| Name | What it is |
|---|---|
| `mvp_charts.apps.MvpChartsConfig.tailwind_css` | `tailwind/index.css`, the Tailwind source file that lists the component's classes. |
| `mvp_charts.versions.ECHARTS_SUPPORTED_VERSIONS` | The ECharts versions the package is known to render against, `>=6.0,<7.0`. Not enforced. |

## Static files

| File | What it is |
|---|---|
| `mvp_charts/js/mvp-charts.js` | The browser module. |
