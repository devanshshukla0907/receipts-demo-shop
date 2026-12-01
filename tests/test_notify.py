def test_render_contains_order():
    from shop.notify import render
    assert "order: 7" in render(7, "a@example.com")
