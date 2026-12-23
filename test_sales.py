import pytest
from sales_processor import calculate_total, summarize_region

def test_calculate_total():
  assert calculate_total(4, 250.0) == 1000.0

def test_negative_values():
  with pytest.raises(ValueError):
    calculate_total(-1, 100.0)

def test_summarize_region():
  data=[{"region":"South", "units": 2, "price": 50.0}]
  assert summarize_region(data) == {"South": 100.0}

from sales_processor import apply_discount

def test_apply_discount():
  assert apply_discount(200.0, 10.0) == 180.0
