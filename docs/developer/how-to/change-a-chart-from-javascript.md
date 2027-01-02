# Change a chart from JavaScript

Some things cannot be said from Python, such as a JavaScript formatter or a click handler.
`pyecharts.commons.utils.JsCode` is refused: a chart that carries one raises a `ValueError` naming
the option, because a function cannot be written into JSON. Set it from the browser instead, once
the chart is drawn.

## Listen for the event

Each figure dispatches `mvp-chart:drawn` when its chart is drawn and sized. The event bubbles, its
`target` is the figure, and `event.detail.chart` is the ECharts instance:

```html
<script>
  document.addEventListener("mvp-chart:drawn", (event) => {
    if (event.target.id !== "revenue") return;
    const chart = event.detail.chart;
    chart.setOption({ tooltip: { formatter: (p) => `${p.name}: ${p.value}` } });
    chart.on("click", (p) => { /* … */ });
  });
</script>
```

`setOption` merges into the options the server built, so they stay as they were.

The listener has to exist before the chart is drawn. An inline script anywhere in the page does, and
so does a script loaded before `mvp-charts.js`. A script that runs only after the page has loaded can
miss the event.

## Reach a chart that is already drawn

`echarts.getInstanceByDom()` returns the instance for a figure's drawing surface:

```js
const surface = document.querySelector("#revenue [data-mvp-chart-surface]");
const chart = echarts.getInstanceByDom(surface);
```
