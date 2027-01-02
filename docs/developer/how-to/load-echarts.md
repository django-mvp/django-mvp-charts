# Load ECharts

The package ships no copy of ECharts and loads nothing on a reader's behalf. `mvp-charts.js` reads
one thing, `window.echarts`. The supported versions are stated in
`mvp_charts.versions.ECHARTS_SUPPORTED_VERSIONS`, currently `>=6.0,<7.0`. The range is not enforced,
so a version outside it is untested rather than blocked.

## In development

Add a script tag for ECharts to your base template, as in [Getting started](../getting-started.md#load-echarts-and-the-module).
Pin the version, because a URL without one is a different file on any given day, and keep
`integrity` and `crossorigin` together.

## In production

Build a bundle that exposes the library as `window.echarts`, and drop the script tag. ECharts ships
entry points per chart type and component, so a page that imports a line chart and a tooltip pays
for a fraction of the full build.

A bundle must also register the renderer its charts use. A chart that names none is drawn to a
canvas. To use SVG, name it where the chart is built:

```python
from pyecharts import options as opts
from pyecharts.charts import Line

Line(init_opts=opts.InitOpts(renderer="svg"))
```

and register ECharts' `SVGRenderer` in the bundle. SVG stays sharp when the page is zoomed or
printed. The renderer is the only init option carried to the browser. The figure's box decides the
size, so `width` and `height` in `InitOpts` change nothing.

## Under a content security policy

The package emits no script tag, so where the two scripts go, whether they are bundled and whether
they carry a nonce are decisions in your template. The component writes one inline element, a
`<script type="application/json">`, which a browser does not execute and a script policy does not
apply to.
