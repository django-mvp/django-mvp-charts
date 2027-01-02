# django-mvp-charts

django-mvp-charts draws a chart on a Django page. Your view builds the chart in Python with
[pyecharts](https://pyecharts.org), your template places it with one component, `<c-chart>`, and
[Apache ECharts](https://echarts.apache.org/) draws it in the browser.

## What it is for

Putting a chart on a page is mostly plumbing: turn the data into JSON, write an element with an id,
write a script that finds the element and gives the JSON to a charting library, and do it all again
on the next page. The package does that plumbing and nothing else. It has no models, views, URLs,
migrations or settings, and it does not add options on top of pyecharts. Whatever pyecharts
serialises is what reaches the browser.

It ships three things:

- the `<c-chart>` component, which writes the figure, its accessible text and the chart's options;
- one script, `mvp_charts/js/mvp-charts.js`, which draws every chart on the page and keeps each at
  the size of its box;
- a Tailwind source file that lists the classes the component writes.

It does not ship ECharts. Your project supplies it.

## Where to start

| To | Read |
|---|---|
| Install the package and draw a first chart | [Getting started](getting-started.md) |
| Pass querysets, durations, numpy or pandas values | [Give a chart values it can carry](how-to/give-a-chart-values-it-can-carry.md) |
| Give a chart a size | [Size a chart](how-to/size-a-chart.md) |
| Make a chart readable without seeing it | [Make a chart accessible](how-to/make-a-chart-accessible.md) |
| Tell series apart without colour | [Patterns as well as colour](https://github.com/django-mvp/django-mvp-charts#patterns-as-well-as-colour) |
| Change a drawn chart from JavaScript | [Change a chart from JavaScript](how-to/change-a-chart-from-javascript.md) |
| Draw a chart that arrives after the page loads | [Draw a chart that arrives later](how-to/draw-a-chart-that-arrives-later.md) |
| Load ECharts in production | [Load ECharts](how-to/load-echarts.md) |
| Find out why a chart is blank | [Fix a chart that does not draw](how-to/fix-a-chart-that-does-not-draw.md) |
| Look up an attribute, tag or event | [Reference](../reference/index.md) |
| Use it in a django-mvp project | [Using it with django-mvp](django-mvp.md) |

## Requirements

- Python 3.12 or 3.13
- Django 5.2, 6.0 or 6.1
- django-mvp 0.50 up to, but not including, 0.55
- pyecharts 2.1 or later, below 3.0
- ECharts 6, which you load yourself. The supported range is `mvp_charts.versions.ECHARTS_SUPPORTED_VERSIONS`.
