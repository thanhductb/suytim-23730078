import streamlit as st
import pandas as pd
import joblib
import numpy as np

# 1. Cấu hình trang Web - Chuyển sang layout "wide" để không gian rộng rãi
st.set_page_config(
    page_title="Hệ thống Dự báo Suy Tim",
    page_icon="❤️",
    layout="wide"
)

# 2. Load Model đã huấn luyện
try:
    model = joblib.load('model_tim_mach.pkl')
except:
    st.error("Lỗi: Không tìm thấy file model. Hãy chạy file Notebook trước để tạo model!")
    st.stop()

# 3. Chia giao diện thành 2 Panel (Cột trái: 1/4, Cột phải: 3/4)
panel_left, panel_right = st.columns([1, 3], gap="large")

# --- PANEL TRÁI: THÔNG TIN CỦA ANH ĐỨC ---
with panel_left:
    st.markdown("### 👤 THÔNG TIN SINH VIÊN")
    st.success(f"""
    **Họ tên:** Lâm Thanh Đức  
    **MSSV:** 23730078  
    **Lớp:** CN.2023.2
    """)
    st.divider()
    st.caption("Đồ án môn học Phân tích dữ liệu")

# --- PANEL PHẢI: PHẦN CHÍNH DEMO ---
with panel_right:
    st.title("🏥 Hệ thống Hỗ trợ Chẩn đoán Suy Tim")
    st.markdown("---")
    st.write("Nhập các chỉ số lâm sàng của bệnh nhân để dự báo **Phân suất tống máu (Ejection Fraction)**.")

    # Giữ nguyên cấu trúc 2 cột nhập liệu trong phần Demo
    col1, col2 = st.columns(2)

    with col1:
        tuoi = st.number_input("Tuổi bệnh nhân", min_value=1, max_value=120, value=60)
        natri = st.number_input("Natri huyết thanh (mEq/L)", min_value=100.0, max_value=150.0, value=136.0)
        cpk = st.number_input("Men CPK (mcg/L)", min_value=10, max_value=8000, value=582)

    with col2:
        creatinine = st.number_input("Creatinine huyết thanh (mg/dL)", min_value=0.5, max_value=10.0, value=1.2, step=0.1)
        tieu_cau = st.number_input("Số lượng Tiểu cầu (kiloplatelets/mL)", min_value=10000.0, max_value=850000.0, value=250000.0)

    # 4. Xử lý Dự báo (Giữ nguyên logic gốc)
    if st.button("🚀 PHÂN TÍCH KẾT QUẢ", type="primary"):
        input_data = pd.DataFrame([[tuoi, creatinine, natri, tieu_cau, cpk]], 
                                  columns=['Tuoi', 'Creatinine_huyet_thanh', 'Natri_huyet_thanh', 'Tieu_cau', 'Men_CPK'])
        
        prediction = model.predict(input_data)[0]
        
        st.markdown("---")
        st.subheader("📋 KẾT QUẢ PHÂN TÍCH")
        
        col_res1, col_res2 = st.columns([1, 2])
        
        with col_res1:
            st.metric(label="Phân suất tống máu (EF)", value=f"{prediction:.1f}%")
        
        with col_res2:
            if prediction < 30:
                st.error("🔴 CẢNH BÁO NGUY HIỂM: Chức năng tim suy giảm nghiêm trọng. Cần can thiệp y tế ngay lập tức!")
            elif prediction < 45:
                st.warning("🟡 CẢNH BÁO: Chức năng tim suy giảm nhẹ/trung bình. Cần theo dõi sát sao.")
            else:
                st.success("🟢 BÌNH THƯỜNG: Chức năng tim trong giới hạn ổn định.")

        st.write("Vị trí của bệnh nhân trên thang đo:")
        st.progress(min(max(int(prediction), 0), 100))
        st.caption("0% (Suy tim nặng) ......................................... 100% (Khỏe mạnh)")

# Footer
st.markdown("---")
st.markdown("*Đồ án môn học Phân tích dữ liệu")