"""0A 負責：資料存取層（repository.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：sample_db 裡有 1 號雨傘（圖書館）、2 號水壺（餐廳）、3 號雨傘（教室）。
"""
import pytest

import repository


# ---------------- 範例（老師提供）----------------
def test_add_item_returns_new_id(db):
    assert repository.add_item(db, "雨傘", "圖書館", "黑傘") == 1


def test_get_item_not_found_returns_none(db):
    assert repository.get_item(db, 99) is None


# ---------------- 第一輪：請從這裡開始加 ----------------

def test_mark_claimed_already_claimed_returns_false_and_keeps_original_claimer(sample_db):
    assert repository.mark_claimed(sample_db, 1, "小明") is True

    # 重複認領：換另一個人再認領同一件
    assert repository.mark_claimed(sample_db, 1, "小華") is False

    item = repository.get_item(sample_db, 1)
    assert item["status"] == "已認領"
    assert item["claimer"] == "小明"   # 不能被後來的人覆蓋


def test_mark_claimed_nonexistent_item_returns_false_and_changes_nothing(sample_db):
    before = [repository.get_item(sample_db, i) for i in (1, 2, 3)]

    assert repository.mark_claimed(sample_db, 99, "小明") is False

    after = [repository.get_item(sample_db, i) for i in (1, 2, 3)]
    assert after == before             # 既有的三筆都沒被動到
    assert repository.get_item(sample_db, 99) is None   # 也沒有憑空多出 99 號

# ---------------- 第二輪：邊界與錯誤情況 ----------------

def test_w12_category_stats_after_claim(sample_db):
    repository.mark_claimed(sample_db, 1, "⼩明")
    stats = {s["類別"]: s for s in repository.category_stats(sample_db)}
    
    assert stats["⾬傘"]["總件數"] == 2
    assert stats["⾬傘"]["已認領"] == 1
    assert stats["⾬傘"]["待認領"] == 2
