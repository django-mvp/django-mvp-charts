# Fix a chart that does not draw

The package writes nothing into the page when something fails: what a reader sees then is your
decision. Each problem is reported to the browser console, and only there.

| Console message | Cause | Fix |
|---|---|---|
| `mvp-charts: window.echarts is not loaded.` | ECharts did not load, or was loaded after `mvp-charts.js`. | Load ECharts before the module, or expose it as `window.echarts` from your bundle. See [Load ECharts](load-echarts.md). |
| `mvp-charts: <id> did not draw` with an error | ECharts threw while drawing that chart. The other charts on the page still draw. | Read the error. A renderer that your bundle did not register is a common cause. |
| `mvp-charts: <id> has no height to draw into.` | The figure has a width and no height. Usually a percentage height inside an element sized by its content. | Give the tag a `height` or an `aspect-ratio`, or give the element around it a height. See [Size a chart](size-a-chart.md). |

A spinner that never goes away means the chart was never drawn. The package removes the spinner only
when the chart is on the surface. A chart inside a closed panel or an unselected tab is not reported:
it measures nothing, and it draws when the panel opens.

A `ValueError` when the template renders means the chart carries a `JsCode` callback. See
[Change a chart from JavaScript](change-a-chart-from-javascript.md).
