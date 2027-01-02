# Draw a chart that arrives after the page loads

`mvp-charts.js` draws every figure it finds when the page has loaded. A figure added later, such as
one in a fragment that a script inserts, is not drawn by itself. Call `window.mvpCharts.draw` after
inserting it:

```js
container.innerHTML = html;
window.mvpCharts.draw(container);
```

`draw(root)` draws every `[data-mvp-chart]` figure inside `root`, or in the whole document when
called with no argument. It skips a figure that is already drawn, so it is safe to call twice. It
logs to the console, and draws nothing, when `window.echarts` is missing.

The fragment must carry the figure that `<c-chart>` writes, including its options script. Render the
component in the view that returns the fragment.
