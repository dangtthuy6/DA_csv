# 🥗 Nutrition Intelligence System

**Hệ thống phân tích dinh dưỡng, gợi ý chế độ ăn và tính toán công thức nấu ăn thông minh**

Một dự án toàn diện sử dụng dữ liệu USDA Food Database để phân tích sâu dinh dưỡng, đưa ra insight hành động, gợi ý chế độ ăn cá nhân hóa và hỗ trợ tính toán dinh dưỡng thực tế.

---

## Giới thiệu

**Nutrition Intelligence System** là hệ thống phân tích và tư vấn dinh dưỡng được xây dựng bằng Python. Dự án bao gồm 5 module chính, từ làm sạch dữ liệu đến ứng dụng Machine Learning và RAG-style chatbot.

### Mục tiêu dự án
- Phân tích sâu và chuẩn hóa dữ liệu dinh dưỡng từ nguồn thô.
- Xây dựng mô hình gợi ý chế độ ăn thông minh dựa trên trọng số.
- Hỗ trợ tính toán dinh dưỡng công thức nấu ăn thực tế (có tính hao hụt khi chế biến).
- Phát hiện "bẫy dinh dưỡng" và gợi ý thay thế bằng kỹ thuật vector search.

---

## Các Tính Năng Nổi Bật & Chi Tiết Kỹ Thuật

### Phase 0: Data Cleaning & Categorization (`food_analysis.py`)
- Làm sạch tên cột, xử lý missing values, tính toán Calories từ macro nutrients.
- Phân loại thông minh thành **15 Main Groups** và **>50 Sub Groups**.
- Tính **NOVA** (mức độ chế biến), **NDS** (Nutrient Density Score) và **CWS** (Composite Wellness Score).

### Module 1: Nutritional Profiling & Insights (`food_insights.py`)
- So sánh dinh dưỡng giữa các Main Group.
- Top 20 thực phẩm giàu dưỡng chất (Protein, Fiber, Calcium, Iron, Vitamin C...).
- Phân tích Phytonutrients theo Sub Group.

### Module 2: Trend & Comparative Analysis (`food_trends.py`)
- So sánh **Plant-based vs Animal-based**, **Fortified vs Non-fortified**.
- Phân tích tác động của mức độ chế biến **NOVA 1 → NOVA 4**.
- Báo cáo insight hành động chi tiết.

### Module 3: Diet Recommendation System (`diet_recommendation.py`)
- Hỗ trợ **7 chế độ ăn**: Muscle Gain, Keto, Heart Health, Weight Loss, Diabetes Management, Vegan, Clean Eating.
- Kết hợp **Hard Filter** + **Weighted Scoring** (Min-Max Normalization).

### Module 4: Recipe Nutrition Calculator (`recipe_calculator.py`)
- Fuzzy matching nguyên liệu (`difflib`).
- Tích hợp **Cooking Factors** điều chỉnh hao hụt/nở khối lượng khi chế biến (raw, grilled, fried, boiled...).

### Module 5: Machine Learning & RAG Chatbot (`module5_ml_rag.py`)
- **Anomaly Detection** bằng Isolation Forest.
- **Clustering** 6 Food Archetypes bằng K-Means.
- **RAG Assistant** sử dụng Nearest Neighbors (Cosine) để gợi ý thay thế thực phẩm tối ưu.

### Nutrition BI Dashboard (`Nutritional Profiler.pbix`)
Hệ thống tích hợp một Dashboard báo cáo động trên **Power BI** nhằm chuyển hóa các kết quả phân tích dữ liệu nâng cao (CWS, NDS, NOVA) thành các Insights trực quan:
- Hồ sơ dinh dưỡng: Khám phá cấu trúc đa lượng (Protein, Carb, Lipid) và vi chất (Sodium) qua tính năng Drill-down thông minh từ Main Group xuống Sub Group.
- Cân bằng dưỡng chất: So sánh tương quan hàm lượng giữa hai yếu tố Carbohydrate đối lập là Đường (Cần hạn chế) và Chất xơ (Tích cực).
- Giám sát chất lượng: Theo dõi trực quan tỷ lệ thực phẩm siêu chế biến theo thang đo NOVA (1-4) kết hợp bộ lọc nguồn gốc Plant-based.
---

## Cấu Trúc Thư Mục

```text
FOOD/
├── data/
│   └── food.csv                          # Dữ liệu thô 
├── Nutritional Profiler.pbix             # Dashboard Power BI             
├── food_analysis.py                      # Phase 0
├── food_insights.py                      # Module 1
├── food_trends.py                        # Module 2
├── diet_recommendation.py                # Module 3
├── recipe_calculator.py                  # Module 4
├── module5_ml_rag.py                     # Module 5
├── food_cleaned.csv                      # Dữ liệu sạch (quan trọng)
├── module1_outputs/
├── module2_outputs/
├── module3_outputs/
├── module4_outputs/
└── module5_outputs/
```

## Công Nghệ Sử Dụng
- Ngôn ngữ lõi: Python 3.8+
- Xử lý dữ liệu toán học: Pandas, NumPy
- Trực quan hóa Business Intelligence: Power BI Desktop
- Machine Learning: Scikit-learn (IsolationForest, KMeans, StandardScaler, NearestNeighbors)
- Xử lý chuỗi văn bản: difflib (Fuzzy Matching)
- Định lượng lưu trữ: CSV (Cấu trúc bảng), TXT (Nhật ký phân tích hệ thống)

## Hướng Dẫn Cài Đặt & Chạy Hệ Thống

### 1. Chuẩn bị môi trường & Cài đặt thư viện
```bash

git clone <your-repo-url>
cd Nutrition-Intelligence-System

# Cài đặt các thư viện lõi chuyên dụng cho Data Science
pip install pandas numpy scikit-learn
```
### 2. Thực thi tuần tự Pipeline dữ liệu

```bash
# Bước 0: Bắt buộc chạy đầu tiên để tạo file nền tảng food_cleaned.csv
python food_analysis.py

# Bước 1: Trích xuất các hồ sơ insight và xếp hạng dinh dưỡng nâng cao
python food_insights.py

# Bước 2: Phân tích xu hướng đối chứng và tác động của thực phẩm siêu chế biến
python food_trends.py

# Bước 3: Khởi chạy bộ máy gợi ý thực phẩm tối ưu hóa theo 7 chế độ ăn
python diet_recommendation.py

# Bước 4: Chạy thử nghiệm công cụ tính toán nhãn dinh dưỡng cho công thức nấu ăn
python recipe_calculator.py

# Bước 5: Thực thi các thuật toán Học máy và chạy mô phỏng Trợ lý dinh dưỡng AI RAG
python module5_ml_rag.py
```
## Kết Quả Đầu Ra Thực Tế (Expected Outputs)
Mỗi module sau khi thực thi thành công sẽ tạo lập các thư mục tương ứng chứa:

- module1_outputs/: File top_50_healthy_cws.csv, top_50_highest_nds.csv, và báo cáo top_20_nutrients.txt.

- module2_outputs/: Báo cáo chuyên sâu comparative_insights_report.txt đúc kết chiến lược hành động.

- module3_outputs/: 7 tệp dữ liệu CSV riêng biệt cho 7 chế độ ăn (Ví dụ: top_10_muscle_gain.csv, top_10_keto_diet.csv) cùng báo cáo tổng hợp diet_recommendations_report.txt.

- module4_outputs/: Tệp recipe_nutrition_labels.txt in nhãn năng lượng dạng thương mại cùng các file CSV chi tiết thành phần nguyên liệu đã qua quy đổi khối lượng thô.

- module5_outputs/: Nhật ký phản hồi sinh tự động của bot rag_assistant_log.txt chứng minh khả năng tìm kiếm món ăn thay thế thông minh và tệp detected_anomalies.csv chứa danh sách bẫy dinh dưỡng.

## Nutrition BI Dashboard (`Nutritional Profiler.pbix`)

Hệ thống tích hợp một Dashboard báo cáo động trên **Power BI Desktop** nhằm trực quan hóa toàn bộ cơ sở dữ liệu đã chuẩn hóa, biến các chỉ số thuật toán phức tạp từ Python (NDS, CWS, NOVA) thành các Insights hành động có thể tương tác trực tiếp.

### Kiến trúc Giao diện & Các Visual Cốt lõi
### Nutrition BI Dashboard
![Nutrition Dashboard](Nutrition.png)
Dashboard được thiết kế theo quy chuẩn Executive Layout (Bộ lọc bên trái, Chỉ số tổng quan ở trên, Biểu đồ phân tích chuyên sâu ở trung tâm):

1. **Thanh Điều hướng & Khối Bộ lọc Thông minh (Cạnh trái):**
   - Tích hợp 5 Slicers đa tầng cho phép lọc chéo toàn diện: `main_group` (Nhóm chính), `sub_group` (Nhóm phụ), `cluster_name` (Phân cụm AI), `nova_level` (Mức độ chế biến) và bộ lọc nhãn lối sống nguồn gốc thực vật `is_plant_based`.
  
2. **Dãy Chỉ số Hiệu năng Chính (Top KPI Cards):**
   - Hệ thống 6 thẻ đo lường động hiển thị các giá trị trọng yếu của tập dữ liệu đang lọc: **Tổng số mẫu thực phẩm**, Giá trị trung bình của **Đạm (g)**, **NDS (Mật độ dinh dưỡng)**, **Health Score (Điểm sức khỏe)**, **Calo (kcal)** và **Sodium (mg)**.

3. **Hồ sơ Phân bổ Thành phần Dinh dưỡng (Main Stacked Column Chart - Dưới cùng):**
   - **Tính năng Drill-down Trọng tâm:** Trực quan hóa cấu trúc dinh dưỡng đa lượng bao gồm `Protein (g)`, `Carbohydrate (g)`, và `Lipid (g)` đồng bộ theo phân cấp từ `main_group` xuống từng `sub_group`.
   - **Tích hợp Vi chất Ẩn (Tooltip Embedding):** Hàm lượng vi chất **Sodium (mg)** được nhúng trực tiếp vào ô Tooltips. Giải pháp kỹ thuật này giúp giữ nguyên tỷ lệ đồ thị (tránh lệch thước đo giữa Gram và Milligram) nhưng vẫn bóc tách được phân bố vi chất chi tiết khi người dùng rà chuột qua từng cột dữ liệu sau khi khoan sâu (Drill-down).

4. **So sánh Cân bằng Carbohydrate Đặc biệt (Clustered Bar Chart - Giữa):**
   - Biểu đồ thanh cụm nằm ngang so sánh trực diện hai yếu tố đối lập: **Chất xơ (Fiber)** (Yếu tố tích cực) và **Đường tổng số (Sugar)** (Yếu tố cần hạn chế) trung bình của các nhóm, giúp nhận diện nhanh chất lượng carbohydrate của thực phẩm.

5. **Giám sát Mức độ Siêu chế biến (Donut Chart - Góc phải):**
   - Biểu đồ bánh chỉ rõ tỷ lệ phân bổ số lượng thực phẩm dựa trên thang đo **NOVA Level (1-4)**, giúp kiểm soát trực quan bẫy thực phẩm công nghiệp siêu chế biến trong hệ thống.

## 🔍 Key Findings

- Plant-based foods có CWS trung bình cao hơn Animal-based foods.
- Thực phẩm NOVA 4 có mật độ dinh dưỡng thấp nhất.
- Fortified foods giúp cải thiện NDS đáng kể.
- Leafy Greens là nhóm thực phẩm có NDS cao nhất.
- Isolation Forest phát hiện nhiều thực phẩm có lượng Sodium và Sugar bất thường.