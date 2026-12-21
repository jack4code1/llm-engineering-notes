"""用标准库回放同一天、同一时区的虚构整卡分配记录。"""

import sqlite3
from contextlib import closing

ROWS = [
    ("J101", "G7", "09:50", "10:05"),
    ("J102", "G7", "10:05", "10:20"),
    ("J103", "G8", "09:55", "10:15"),
]


def jobs_at(db, gpu, at, complete_through):
    """时间用零填充 HH:MM。None 表示数据尚不完整，空列表表示无匹配。"""
    if at > complete_through:
        return None
    result = db.execute(
        """SELECT DISTINCT job FROM allocation
           WHERE gpu = :gpu AND begin_at <= :at AND :at < end_at
           ORDER BY job""",
        {"gpu": gpu, "at": at},
    )
    return [row[0] for row in result]


def main():
    cases = [
        ("G7", "10:02", "10:20", ["J101"]),
        ("G7", "10:05", "10:20", ["J102"]),
        ("G7", "10:08", "10:20", ["J102"]),
        ("G7", "10:20", "10:20", []),
        ("G8", "10:02", "10:20", ["J103"]),
        ("G7", "10:02", "10:01", None),
    ]
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE allocation(job TEXT, gpu TEXT, begin_at TEXT, end_at TEXT)")
        db.executemany("INSERT INTO allocation VALUES (?, ?, ?, ?)", ROWS)
        for gpu, at, watermark, expected in cases:
            actual = jobs_at(db, gpu, at, watermark)
            if actual != expected:
                raise AssertionError((gpu, at, actual, expected))
            print(gpu, at, "完整至", watermark, "=>", actual)
    print(f"{len(cases)} 个回放用例通过")


if __name__ == "__main__":
    main()
