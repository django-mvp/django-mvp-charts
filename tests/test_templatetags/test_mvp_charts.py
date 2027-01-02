"""Tests for `{% chart_options %}`, mirroring `mvp_charts/templatetags/mvp_charts.py`.

Calls the tag function directly rather than through a template — Django's
``simple_tag`` decorator leaves the function itself callable, and that is
enough to cover what the tag produces, without a Cotton compile step.
"""

import json
from datetime import UTC, date, datetime, timedelta
from decimal import Decimal
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
import pytest
from django.contrib.auth.models import Group
from pyecharts import options as opts
from pyecharts.charts import Bar, Line
from pyecharts.commons.utils import JsCode

from mvp_charts.templatetags.mvp_charts import callback_option_name, chart_options


class TestChartOptions:
    def test_it_returns_what_the_chart_dumped(self):
        chart = Line().add_xaxis(["Jan"]).add_yaxis("Revenue", [12])
        assert json.loads(chart_options(chart)) == json.loads(chart.dump_options())

    def test_it_neither_adds_a_key_nor_removes_one(self):
        chart = Line().add_xaxis(["Jan"]).add_yaxis("Revenue", [12])
        assert set(json.loads(chart_options(chart))) == set(
            json.loads(chart.dump_options())
        )

    def test_the_three_sequences_that_end_a_script_early_are_escaped(self):
        chart = Line().add_xaxis(["a</script>&b"]).add_yaxis("s", [1])
        rendered = chart_options(chart)
        assert "<" not in rendered
        assert ">" not in rendered
        assert "&" not in rendered
        assert json.loads(rendered)["xAxis"][0]["data"] == ["a</script>&b"]

    def test_the_output_is_marked_safe_so_django_does_not_escape_it_again(self):
        chart = Line().add_xaxis(["Jan"]).add_yaxis("Revenue", [12])
        assert hasattr(chart_options(chart), "__html__")


def chart_with_a_callback(**tooltip_kwargs):
    """A chart whose tooltip formatter is a JavaScript function."""
    return (
        Line()
        .add_xaxis(["Jan"])
        .add_yaxis(
            "Revenue",
            [12],
            tooltip_opts=opts.TooltipOpts(
                formatter=JsCode("function(p){return p.name;}"), **tooltip_kwargs
            ),
        )
    )


class TestChartOptionsRejectsJavaScriptCallbacks:
    def test_a_chart_carrying_a_callback_is_refused(self):
        with pytest.raises(ValueError):
            chart_options(chart_with_a_callback())

    def test_nothing_that_is_returned_is_ever_unparseable(self):
        try:
            rendered = chart_options(chart_with_a_callback())
        except ValueError:
            return
        json.loads(rendered)

    def test_the_refusal_names_the_option_the_callback_sits_on(self):
        with pytest.raises(ValueError, match="formatter"):
            chart_options(chart_with_a_callback())

    def test_the_refusal_points_at_the_route_that_does_work(self):
        with pytest.raises(ValueError, match="getInstanceByDom"):
            chart_options(chart_with_a_callback())

    def test_it_names_whichever_option_carries_the_callback(self):
        chart = (
            Bar()
            .add_xaxis(["Jan"])
            .add_yaxis(
                "Revenue",
                [12],
                itemstyle_opts=opts.ItemStyleOpts(
                    color=JsCode("function(){return 1;}")
                ),
            )
        )
        with pytest.raises(ValueError, match="color"):
            chart_options(chart)

    def test_a_chart_without_a_callback_is_untouched_by_the_check(self):
        chart = Line().add_xaxis(["Jan"]).add_yaxis("Revenue", [12])
        assert json.loads(chart_options(chart)) == json.loads(chart.dump_options())

    def test_a_label_carrying_the_sentinel_is_refused_without_being_blamed(self):
        chart = Line().add_xaxis(["--x_x--0_0--"]).add_yaxis("s", [1])
        with pytest.raises(ValueError) as refusal:
            chart_options(chart)
        assert "carries a JavaScript callback" not in str(refusal.value)
        assert "did not serialise as JSON" in str(refusal.value)


class TestCallbackOptionName:
    def test_it_reads_the_key_immediately_before_the_divergence(self):
        assert (
            callback_option_name(
                '{"formatter": fn, "x": 1}', '{"formatter": "fn", "x": 1}'
            )
            == "formatter"
        )

    def test_it_returns_nothing_when_no_key_precedes_the_divergence(self):
        assert callback_option_name("[1]", "[2]") is None

    def test_it_returns_nothing_when_the_two_agree(self):
        assert callback_option_name('{"a": 1}', '{"a": 1}') is None


def axis(values):
    """The category axis a chart carries for ``values``."""
    chart = Line().add_xaxis(values).add_yaxis("Series", [1] * len(values))
    return json.loads(chart_options(chart))["xAxis"][0].get("data")


def series(values):
    """The series values a chart carries for ``values``, in order."""
    chart = Line().add_xaxis(list(range(len(values)))).add_yaxis("Series", values)
    return [point[1] for point in json.loads(chart_options(chart))["series"][0]["data"]]


class TestValuesAViewProduces:
    """What happens to each kind of value a view hands a chart, as the guide
    "Give a chart values it can carry" describes. A value that is lost is
    shown with the conversion that carries it."""

    def test_dates_and_naive_datetimes_travel_as_iso_text(self):
        assert axis([date(2026, 1, 2), datetime(2026, 1, 2, 10, 30)]) == [
            "2026-01-02",
            "2026-01-02T10:30:00",
        ]

    def test_an_aware_datetime_keeps_its_offset(self):
        moment = datetime(2026, 1, 2, 10, 30, tzinfo=ZoneInfo("Europe/Berlin"))

        assert axis([moment, moment.astimezone(UTC)]) == [
            "2026-01-02T10:30:00+01:00",
            "2026-01-02T09:30:00+00:00",
        ]

    def test_decimals_travel_as_numbers_and_none_as_a_gap(self):
        assert series([Decimal("1.5"), None, float("nan")]) == [1.5, None, None]

    def test_a_timedelta_is_lost_and_its_seconds_are_carried(self):
        length = timedelta(minutes=90)

        assert series([length]) == [None]
        assert series([length.total_seconds()]) == [5400.0]

    @pytest.mark.django_db
    def test_a_queryset_on_an_axis_is_lost_and_a_list_of_it_is_carried(self):
        Group.objects.bulk_create([Group(name="Admins"), Group(name="Editors")])
        names = Group.objects.order_by("name").values_list("name", flat=True)

        assert axis(names) is None
        assert axis(list(names)) == ["Admins", "Editors"]

    @pytest.mark.django_db
    def test_a_queryset_of_numbers_is_carried_as_a_series(self):
        Group.objects.bulk_create([Group(name="Admins"), Group(name="Editors")])
        ids = list(Group.objects.order_by("name").values_list("id", flat=True))

        assert (
            series(Group.objects.order_by("name").values_list("id", flat=True)) == ids
        )

    def test_numpy_integers_and_booleans_are_lost_and_item_carries_them(self):
        values = [np.int64(3), np.bool_(True)]

        assert series(values) == [None, None]
        assert series([value.item() for value in values]) == [3, True]

    def test_a_numpy_float_travels_as_a_number(self):
        assert series([np.float64(2.5)]) == [2.5]

    def test_a_numpy_array_loses_its_integers_and_tolist_carries_them(self):
        values = np.array([1, 2])

        assert series(values) == [None, None]
        assert series(values.tolist()) == [1, 2]

    def test_a_numpy_array_or_a_pandas_series_is_refused_on_an_axis(self):
        for values in (np.array([1, 2]), pd.Series([1, 2])):
            with pytest.raises(ValueError, match="non-native data structures"):
                axis(values)
            assert axis(values.tolist()) == [1, 2]

    def test_a_numpy_datetime_is_lost_and_tolist_carries_it(self):
        values = np.array(["2026-01-02T10:00"], dtype="datetime64[s]")

        assert axis(list(values)) == [None]
        assert axis(values.tolist()) == ["2026-01-02T10:00:00"]

    def test_a_pandas_timestamp_travels_as_iso_text_with_its_offset(self):
        moment = pd.Timestamp("2026-01-02 10:00", tz="Europe/Berlin")

        assert axis([moment]) == ["2026-01-02T10:00:00+01:00"]

    def test_pandas_missing_values_need_none_before_they_travel(self):
        assert axis([pd.NaT]) == ["NaT"]
        assert series([pd.NA]) == [None]
        assert axis([None if pd.isna(pd.NaT) else pd.NaT]) == [None]
