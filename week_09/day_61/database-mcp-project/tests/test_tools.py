
import pytest

from server.database import list_tables, query_database


def test_list_tables():
    tables = list_tables()

    assert "products" in tables
    assert "customers" in tables
    assert "sales" in tables


def test_query_products():
    products = query_database("SELECT * FROM products")

    assert len(products) == 5
    assert products[0]["name"] == "Laptop"
    assert products[0]["price"] == 75000


def test_write_query_is_rejected():
    with pytest.raises(ValueError):
        query_database("DELETE FROM products")
