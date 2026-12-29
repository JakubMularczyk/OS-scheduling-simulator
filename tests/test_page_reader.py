from paging.page_reader import read_pages


def test_read_pages(tmp_path):
    path = tmp_path / "pages.csv"
    path.write_text("page\n1\n2\n1\n")

    assert read_pages(path) == [1, 2, 1]
