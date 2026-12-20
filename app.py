
# QUẢN LÝ ĐIỂM SINH VIÊN BẰNG STREAMLIT

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Cấu hình giao diện
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    layout="wide"
)

# 2. Tạo dữ liệu sinh viên
data = {
    "Họ và tên": [
        "Nguyễn Bình An",
        "Trần Minh Bình",
        "Lê Ngọc Chi",
        "Phạm Quốc Dũng",
        "Võ Thu Hà",
        "Nguyễn Hoàng Lan",
        "Trần Gia Minh",
        "Lê Thành Nam",
        "Phạm Minh Phúc",
        "Đặng Thu Trang"
    ],
    "Chuyên cần": [8, 9, 7, 10, 8, 7, 9, 8, 7, 10],
    "Giữa kỳ": [7, 8, 8, 9, 7, 6, 9, 7, 8, 9],
    "Cuối kỳ": [8, 9, 7, 9, 8, 7, 8, 8, 9, 10]
}

df = pd.DataFrame(data)

# 3. Tính điểm tổng kết
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
)

# 4. Xếp loại sinh viên
def xepLoai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xepLoai)

# 5. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.write("Ứng dụng quản lý và thống kê kết quả học tập của sinh viên.")

# 6. Hiển thị bảng điểm
st.subheader("BẢNG ĐIỂM SINH VIÊN")
st.dataframe(df, use_container_width=True)

# 7. Thống kê
st.subheader("THỐNG KÊ KẾT QUẢ HỌC TẬP")

diemTrungBinh = df["Tổng kết"].mean()
sinhVienCaoNhat = df.loc[df["Tổng kết"].idxmax()]
sinhVienThapNhat = df.loc[df["Tổng kết"].idxmin()]
soSinhVienDat = (df["Tổng kết"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diemTrungBinh, 2))
col2.metric("Điểm cao nhất", round(sinhVienCaoNhat["Tổng kết"], 2))
col3.metric("Điểm thấp nhất", round(sinhVienThapNhat["Tổng kết"], 2))
col4.metric("Số sinh viên đạt", soSinhVienDat)

st.write("Sinh viên có điểm cao nhất:", sinhVienCaoNhat["Họ và tên"])
st.write("Sinh viên có điểm thấp nhất:", sinhVienThapNhat["Họ và tên"])

# 8. Chọn sinh viên bằng Selectbox
st.subheader("TRA CỨU THÔNG TIN SINH VIÊN")

tenSinhVien = st.selectbox(
    "Vui lòng chọn sinh viên:",
    df["Họ và tên"]
)

sinhVien = df[df["Họ và tên"] == tenSinhVien].iloc[0]

st.write("Họ và tên:", sinhVien["Họ và tên"])
st.write("Điểm chuyên cần:", sinhVien["Chuyên cần"])
st.write("Điểm giữa kỳ:", sinhVien["Giữa kỳ"])
st.write("Điểm cuối kỳ:", sinhVien["Cuối kỳ"])
st.write("Điểm tổng kết:", round(sinhVien["Tổng kết"], 2))
st.write("Xếp loại:", sinhVien["Xếp loại"])

# 9. Vẽ biểu đồ
st.subheader("BIỂU ĐỒ ĐIỂM TỔNG KẾT")

fig, ax = plt.subplots(figsize=(12, 6))

ax.barh(df["Họ và tên"], df["Tổng kết"])

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)

fig.tight_layout()

st.pyplot(fig)

# 10. Thông tin người tạo ứng dụng
st.markdown("---")

st.caption(
    "Người tạo: Võ Hà Nghĩa Dũng - MSSV: 051208011746"
)
