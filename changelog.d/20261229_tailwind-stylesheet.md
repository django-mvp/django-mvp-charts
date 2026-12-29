### Added

- The app names a Tailwind stylesheet, `mvp_charts/tailwind/index.css`, through `MvpChartsConfig.tailwind_css`. A project built with django-mvp's `mvp_tailwind` command gets the chart component's classes from its one build, and any other project can import the file from its own Tailwind entry stylesheet.
