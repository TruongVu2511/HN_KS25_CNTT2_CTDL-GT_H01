"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("MAY01")
    q.enqueue("MAY02")
    q.enqueue("MAY03")

    assert q.roi_hang("MAY03") == True

    q.enqueue("MAY04")

    assert q.dequeue() == "MAY01"
    assert q.dequeue() == "MAY02"
    assert q.dequeue() == "MAY04"


def test_roi_may_dau_hang():
    q = LinkedQueue()

    q.enqueue("MAY01")
    q.enqueue("MAY02")

    assert q.roi_hang("MAY01") == True

    assert q.dequeue() == "MAY02"