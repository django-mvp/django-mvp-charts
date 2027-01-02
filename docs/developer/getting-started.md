# Getting started

This page installs the package and draws one chart. It assumes a project built with django-mvp. See
[Using it with django-mvp](django-mvp.md) for what that gives the package.

## Install

```bash
pip install django-mvp-charts
```

Add the app after `mvp`:

```python
INSTALLED_APPS = [
    # ...
    "mvp",
    "mvp_charts",
]
```

## Load ECharts and the module

The package emits no script tag, so add two to a template that extends `mvp/base.html`, in its
`extra_js` block. Load them on every page that shows a chart:

```html+django
{% load static %}
{% block extra_js %}
  {{ block.super }}
  <script src="https://cdn.jsdelivr.net/npm/echarts@6.1.0/dist/echarts.min.js"
          integrity="sha384-C2iskrW/uPW46KzOjrvJIQo4YkV8lkD+QS0CrDN18IIPIpT/g2USu8bTP3nvmIAD"
          crossorigin="anonymous"
          referrerpolicy="no-referrer"></script>
  <script defer src="{% static 'mvp_charts/js/mvp-charts.js' %}"></script>
{% endblock extra_js %}
```

The first tag loads ECharts from a CDN, which suits development. `mvp-charts.js` reads
`window.echarts`, so anything that puts the library there works. See [Load ECharts](how-to/load-echarts.md)
for production. Keep `crossorigin` with `integrity`: a browser checks the hash only on a request
made in CORS mode.

## Build a chart in a view

A chart is a pyecharts object. Put it in the template context:

```python
from django.views.generic import TemplateView
from pyecharts.charts import Line


class RevenueView(TemplateView):
    template_name = "revenue.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["revenue"] = (
            Line()
            .add_xaxis(["Jan", "Feb", "Mar"])
            .add_yaxis("Revenue", [820, 932, 901])
        )
        return context
```

Dates, times, `Decimal` values and `None` in the data are serialised by pyecharts, so there is
nothing to convert first. A `timedelta`, a queryset used as axis labels, and numpy and pandas values
need converting: see [Give a chart values it can carry](how-to/give-a-chart-values-it-can-carry.md).

## Place it in a template

```html+django
<c-chart :chart="revenue"
         id="revenue"
         height="320px"
         name="Monthly revenue"
         description="Revenue by month, rising from January to a peak in February." />
```

`chart` takes a colon because it is a Python value. `id` and `chart` are required. Open the page:
a spinner shows while ECharts loads, then the chart replaces it.

If nothing draws, open the browser console and read
[Fix a chart that does not draw](how-to/fix-a-chart-that-does-not-draw.md).

## Build the component's classes

The component's markup uses Tailwind utility classes and daisyUI's `loading` classes, and Tailwind
generates only the classes it finds in the files it scans. In a project built with django-mvp,
`mvp_tailwind` finds the package's `mvp_charts/tailwind/index.css` through
`MvpChartsConfig.tailwind_css`, so nothing needs adding. Any other project imports the file from its
own Tailwind entry stylesheet:

```css
@import "../.venv/lib/python3.12/site-packages/mvp_charts/tailwind/index.css";
```

The file lists classes and defines no rules, and carries no daisyUI or theme: your build supplies
both.

## Next

- [Size a chart](how-to/size-a-chart.md)
- [Make a chart accessible](how-to/make-a-chart-accessible.md)
- [Reference](../reference/index.md)
