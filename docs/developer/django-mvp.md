# Using it with django-mvp

The package depends on django-mvp (0.50 up to, but not including, 0.55), and is meant for pages
that extend `mvp/base.html`.

## What django-mvp gives it

- **A place for the scripts.** django-mvp's base template has an `extra_js` block. Override it,
  call `{{ block.super }}`, and add the ECharts and module script tags, as
  [Getting started](getting-started.md#load-echarts-and-the-module) shows.
- **The classes.** The component writes Tailwind utility classes and daisyUI's `loading` classes.
  django-mvp's `mvp_tailwind` command builds every installed app that names a Tailwind stylesheet on
  its app config, and this package names one, so the classes come from the project's one build.

## What it leaves to django-mvp

- Composing several charts into a dashboard. The component draws one chart.
- The theme. Nothing here reads the daisyUI theme or recolours a chart when the theme changes. Give
  the chart the colours you want where you build it.

## Install order

List `mvp_charts` after `mvp` in `INSTALLED_APPS`. The package does not depend on django-cotton
directly: django-mvp requires it, and the component is a Cotton component.
