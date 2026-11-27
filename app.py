"""Local function-level AST/APTED research demo. Never executes user code."""
from __future__ import annotations

import ast
from dataclasses import asdict

import streamlit as st

from ast_clone.normalizer import compare_normalized_sources, NormalizationError
from ast_clone.baseline import select_function
from ast_clone.rules import RULE_ORDER
from ast_clone.ui_inputs import decode_upload, function_names
from examples.compare_normalized import CASES

INPUT_ERRORS = (SyntaxError, UnicodeError, ValueError, TypeError, RecursionError, LookupError, OverflowError)
RULE_LABELS = {"R1": "R1 — Đảo nhánh if", "R2": "R2 — Gộp điều kiện lồng", "R3": "R3 — Chuẩn hóa return sớm"}


def source_panel(side, default_source):
    st.subheader(f"Hàm {side}")
    mode = st.radio("Nguồn mã", ("Dán mã", "Tải tệp .py"), horizontal=True,
                    key=f"mode_{side}")
    try:
        if mode == "Dán mã":
            key = f"source_{side}"
            if key not in st.session_state:
                st.session_state[key] = default_source
            source = st.text_area("Mã Python", value=None, height=260, key=key)
        else:
            uploaded = st.file_uploader("Chọn tệp .py (tối đa 256 KiB)", type=["py"], key=f"upload_{side}")
            if uploaded is None:
                return None, None
            source = decode_upload(uploaded.name, uploaded.getvalue())
            with st.expander("Xem mã đã tải"):
                st.code(source, language="python")
        names = function_names(source)
        name = st.selectbox("Hàm cấp tệp (tên duy nhất)", names, key=f"function_{side}")
        return source, name
    except INPUT_ERRORS as exc:
        st.error(f"Mã {side} không hợp lệ: {exc}")
        return None, None


def show_match(label, match):
    st.markdown(f"**{label}**")
    x, y = st.columns(2)
    x.metric("Tree Edit Distance", match.distance)
    y.metric("Điểm tương đồng", f"{match.similarity:.4f}")
    st.caption(f"Kích thước cây: A = {match.left_size} · B = {match.right_size}")
    st.progress(match.similarity)


def show_result(result, sources):
    st.divider()
    st.subheader("Kết quả so khớp cấu trúc")
    left, right = st.columns(2)
    with left:
        show_match("AST gốc", result.baseline)
    with right:
        show_match("AST sau chuẩn hóa", result.normalized)
    st.write(f"Thay đổi similarity: {result.normalized.similarity - result.baseline.similarity:+.4f}")
    st.caption("Công thức: 1 − TED / (n + m − 1). Điểm cấu trúc không phải xác suất sao chép.")
    for (side, normal), (source, name) in zip((("A", result.left), ("B", result.right)), sources):
        with st.expander(f"Hàm {side} — {normal.function.name}: mã chuẩn hóa và nhật ký"):
            st.code(ast.unparse(normal.function), language="python")
            st.write(f"Số lượt chuẩn hóa: {normal.passes}")
            if normal.events:
                st.dataframe([asdict(event) for event in normal.events], hide_index=True, width="stretch")
            else:
                st.info("Không có sự kiện (tắt hết quy tắc hoặc không gặp cấu trúc phù hợp).")
        with st.expander(f"Hàm {side} — cây cú pháp trước và sau"):
            before, after = st.columns(2)
            before.caption("AST gốc (bỏ vị trí)")
            before.code(ast.dump(select_function(source, name), include_attributes=False, indent=2), language="text")
            after.caption("AST sau chuẩn hóa (bỏ vị trí)")
            after.code(ast.dump(normal.function, include_attributes=False, indent=2), language="text")
            st.caption("Cây cú pháp Python dạng văn bản; kích thước ở trên tính theo biểu diễn ast-fields-v1 dùng APTED.")


def main():
    st.set_page_config(page_title="Nhóm 10 | AST/APTED", page_icon="🌳", layout="wide")
    st.title("So khớp hàm Python bằng AST")
    st.caption("NHÓM 10 · Nghiên cứu khoa học · Bản bàn giao M6")
    st.info("Phân tích tĩnh trên máy này. Mã nhập/tải lên không được thực thi. Không kết luận đạo văn.")
    st.sidebar.header("Cấu hình")
    rules = tuple(r for r in RULE_ORDER if st.sidebar.checkbox(RULE_LABELS[r], value=True, key=f"rule_{r}"))
    st.sidebar.caption("Tắt tất cả để so AST gốc; thứ tự áp dụng cố định R2 → R3 → R1.")
    st.sidebar.caption("Giới hạn: 256 KiB/mã, tối đa 1500 nút cây biểu diễn, độ sâu 80.")
    st.sidebar.caption("Ngưỡng nghiên cứu đã khóa ở M4; demo chỉ hiển thị điểm, không kết luận clone/đạo văn. Không dùng dữ liệu test để demo.")
    demo = st.sidebar.selectbox("Mẫu minh họa", [name for name, _, _ in CASES], index=2)
    st.sidebar.caption("Đổi mẫu sẽ thay mã trong hai ô dán; không thay tệp đã tải.")
    _, sample_a, sample_b = next(case for case in CASES if case[0] == demo)
    if st.session_state.get("last_demo") != demo:
        st.session_state["source_A"] = sample_a
        st.session_state["source_B"] = sample_b
        st.session_state["last_demo"] = demo
    a, b = st.columns(2)
    with a:
        left, left_name = source_panel("A", sample_a)
    with b:
        right, right_name = source_panel("B", sample_b)
    if st.button("So sánh hai hàm", type="primary", disabled=left is None or right is None):
        try:
            with st.spinner("Đang tính khoảng cách APTED..."):
                result = compare_normalized_sources(left, right, rules, left_name, right_name)
            show_result(result, ((left, left_name), (right, right_name)))
        except (*INPUT_ERRORS, NormalizationError, RuntimeError) as exc:
            st.error(f"Không thể so khớp: {exc}")


if __name__ == "__main__":
    main()
