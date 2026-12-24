"""0B 負責：商業規則層（service.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：service 的每個函式都回傳 {"ok": ..., "message": ..., "data": ...}，大多只要檢查 ["ok"]。
"""
import pytest
import repository
import service


# ---------------- 範例（老師提供）----------------
def test_report_found_normal(db):
    assert service.report_found(db, "雨傘", "圖書館")["ok"] is True


@pytest.mark.parametrize("item_id, claimer, expected_ok", [
    (1, "王小明", True),      # 正常：認領 1 號
    (99, "王小明", False),    # 錯誤：沒有 99 號
])
def test_claim(sample_db, item_id, claimer, expected_ok):
    assert service.claim(sample_db, item_id, claimer)["ok"] is expected_ok


# ---------------- 第一輪：請從這裡開始加 ----------------
def test_report_found_saves_item(db):  # 案例 1
    r = service.report_found(db, "雨傘", "圖書館", "黑色折疊傘")
    assert r["ok"] is True and r["data"]["id"] == 1
    items = service.search(db, category="雨傘")["data"]["items"]
    assert [it["id"] for it in items] == [1]


def test_search_without_conditions(sample_db):  # 案例 4
    assert service.search(sample_db)["ok"] is False


def test_search_not_found(sample_db):  # 案例 5
    r = service.search(sample_db, category="學生證")
    assert r["ok"] is True and r["data"]["items"] == []


def test_claim_same_item_twice(sample_db):  # 案例 7
    assert service.claim(sample_db, 1, "王小明")["ok"] is True
    assert service.claim(sample_db, 1, "李小華")["ok"] is False
    assert repository.count_claimed_by(sample_db, "李小華") == 0

# ---------------- 第二輪：邊界與錯誤情況 ----------------
