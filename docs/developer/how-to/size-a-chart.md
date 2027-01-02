# Size a chart

A chart is drawn into a canvas, and a canvas has to be told how big it is. The package sets no
default height, minimum or shape. Choose one of three ways.

## Give the tag a height

```html+django
<c-chart :chart="revenue" id="revenue" height="320px" name="Monthly revenue" />
```

`height` is a CSS length. A caption sits below the chart and does not change the chart's height.

## Give the tag a shape

```html+django
<c-chart :chart="signups" id="signups" aspect-ratio="16/9" name="Signups" />
```

The figure takes its width from the page and works the height out from the ratio. Write the ratio as
a number, `2`, or as a fraction, `16/9`. The chart keeps its shape at every width. `aspect-ratio` is
ignored when `height` is also given.

## Fill the element around it

Give neither, and the figure fills the element it sits in:

```html+django
<div style="height: 200px">
  <c-chart :chart="signups" id="signups" name="Signups" />
</div>
```

This suits a grid row, a dashboard tile or a flex child, where the layout already decides the box.
The element around the chart needs a height of its own. A percentage height inside an element sized
by its content resolves to zero, and the chart does not appear.

## The chart follows its box

Each chart watches its own surface with a `ResizeObserver` and redraws when the box changes size:
when the window is resized, a sidebar collapses or a tab reveals content. A chart inside a closed
panel measures nothing and draws itself when the panel opens.
