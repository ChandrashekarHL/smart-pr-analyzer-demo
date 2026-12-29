from shop.stats import page_of_orders
from shop.totals import total


def test_page_of_orders():
    page_of_orders([1, 2, 3, 4, 5], 0, 2)


def test_total():
    total([1000, 2000, 3000])
