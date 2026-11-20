"""Kiểm tra cơ chế chống trùng task và điều kiện nghiệm thu của tracker."""

import tempfile
import unittest
from pathlib import Path

from scripts.progress import (
    ProgressError,
    assert_can_complete,
    assert_can_seal,
    assert_can_start,
    load_json,
    render_board,
    tasks_by_id,
    validate_roadmap,
    validate_state,
)


class ProgressTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from scripts.progress import ROADMAP_FILE, STATE_FILE
        cls.roadmap = load_json(ROADMAP_FILE)
        cls.initial = load_json(STATE_FILE)
        cls.index = validate_roadmap(cls.roadmap)
        # Dùng trạng thái mẫu bất biến: các bài test phải chạy ổn khi
        # người dùng bắt đầu/hoàn thành thêm công việc trong dự án thật.
        cls.fixture = {
            "tasks": {
                task_id: cls.initial["tasks"][task_id]
                for task_id in ("M0-01", "M0-02", "M0-03", "M0-04")
            }
        }

    def test_roadmap_unique_and_without_dependency_cycles(self):
        self.assertGreaterEqual(len(self.index), 30)
        validate_state(self.index, self.initial)

    def test_cannot_restart_completed_task(self):
        with self.assertRaisesRegex(ProgressError, "đã hoàn thành"):
            assert_can_start("M0-03", self.index, self.fixture)

    def test_cannot_skip_dependency(self):
        with self.assertRaisesRegex(ProgressError, "chờ"):
            assert_can_start("M1-02", self.index, self.fixture)

    def test_can_start_first_available_task(self):
        assert_can_start("M0-05", self.index, self.fixture)

    def test_cannot_mark_done_without_existing_artifact(self):
        state = {"tasks": {"M0-01": self.initial["tasks"]["M0-01"],
                           "M0-02": self.initial["tasks"]["M0-02"],
                           "M0-03": self.initial["tasks"]["M0-03"],
                           "M0-04": self.initial["tasks"]["M0-04"],
                           "M0-05": {"status": "doing"}}}
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ProgressError, "thiếu sản phẩm"):
                assert_can_complete("M0-05", self.index, state,
                                    "Đã kiểm thử hợp lệ và có minh chứng đầy đủ", root=Path(directory))

    def test_cannot_mark_done_without_evidence(self):
        state = {"tasks": dict(self.initial["tasks"])}
        state["tasks"]["M0-05"] = {"status": "doing"}
        with self.assertRaisesRegex(ProgressError, "bằng chứng"):
            assert_can_complete("M0-05", self.index, state, "ok")

    def test_milestones_all_have_gates(self):
        self.assertEqual(len(self.roadmap["milestones"]), 7)
        self.assertTrue(all(m.get("gate") for m in self.roadmap["milestones"]))

    def test_cannot_seal_incomplete_milestone(self):
        with self.assertRaisesRegex(ProgressError, "còn task"):
            assert_can_seal("M0", self.roadmap, self.fixture, "Bộ kiểm thử đã đạt nhưng chưa có phê duyệt và snapshot")

    def test_can_seal_only_after_all_milestone_tasks_done(self):
        state = {"tasks": dict(self.fixture["tasks"])}
        for task in self.roadmap["milestones"][0]["tasks"]:
            state["tasks"][task["id"]] = {"status": "done", "evidence": "Mẫu biên bản kiểm thử phục vụ unit test"}
        assert_can_seal("M0", self.roadmap, state, "Đã rà soát đầy đủ tất cả đầu ra theo cổng M0")

    def test_sealed_milestone_with_undone_task_is_invalid(self):
        state = {"tasks": dict(self.fixture["tasks"]),
                 "milestones": {"M0": {"evidence": "Bằng chứng không phù hợp thực tế"}}}
        with self.assertRaisesRegex(ProgressError, "còn task chưa xong"):
            validate_state(self.index, state, self.roadmap)

    def test_board_does_not_claim_task_fraction_is_workload(self):
        board = render_board(self.roadmap, self.fixture)
        self.assertIn("KHÔNG phải khối lượng", board)
        self.assertIn("Mốc bàn giao được xác nhận", board)


if __name__ == "__main__":
    unittest.main()
