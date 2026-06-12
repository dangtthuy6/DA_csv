# Nutrition Intelligence System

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

### Advanced ML Pipeline: Machine Learning & RAG Hub (`module_ml_advanced.py`)
- **Nutritional Classification (Module 3.1):** Huấn luyện mô hình mạnh mẽ `XGBoost Classifier` dựa trên kỹ thuật **Silver Labeling** để phân lớp thực phẩm thành 3 trạng thái cốt lõi: *Healthy, Neutral, Unhealthy* với logic cộng dồn điểm phạt thông minh cho các món ăn công nghiệp.
- **Diet Type Prediction (Module 3.2):** Áp dụng mô hình dự đoán đa nhãn `MultiOutputClassifier` kết hợp thuật toán `RandomForest` để nhận diện đồng thời các chế độ ăn phù hợp độc lập cho từng món ăn (*Keto, Low Sodium, Diabetes Friendly, Muscle Gain*), xử lý an toàn toán tử chia cho 0 cho các nhóm thực phẩm thô Calo thấp bằng NumPy.
- **Two-stage Hybrid Recommendation & Chatbot Core (Module 3.3 & 3.4):** Quy trình tìm kiếm thực phẩm thay thế tối ưu cho Chatbot qua 2 giai đoạn (Two-stage Retrieval & Reranking) tốc độ cao:
  1. *Retrieval (Giai đoạn 1):* Tìm nhanh Top 25 món tương đồng cấu trúc macro nutrients nhất bằng `NearestNeighbors` (Cosine Similarity metric).
  2. *Reranking (Giai đoạn 2):* Áp dụng ma trận trích xuất lát cắt (Vectorized Slicing) lấy xác suất/nhãn dự đoán từ mô hình ML 3.1 và 3.2 để chấm điểm lai (`hybrid_score`), tự động đẩy thực phẩm an toàn, ít calo và khớp mục tiêu ăn kiêng của người dùng lên vị trí số 1.


## Cấu Trúc Thư Mục

```text
FOOD/
├── data/
│   └── food.csv                        # Dữ liệu thô          
├── food_analysis.py                    # Phase 0
├── food_insights.py                    # Module 1
├── food_trends.py                      # Module 2
├── diet_recommendation.py              # Module 3
├── recipe_calculator.py                # Module 4
├── module5_ml_rag.py                   # Module 5 (Isolation Forest & K-Means cơ bản)
├── module_ml_advanced.py               # Pipeline ML Chuyên sâu (XGBoost & RAG Core)
├── food_cleaned.csv                    # Dữ liệu sạch (quan trọng)
├── module1_outputs/                    # Đầu ra hồ sơ dinh dưỡng
├── module2_outputs/                    # Đầu ra phân tích xu hướng đối chứng NOVA
├── module3_outputs/                    # Đầu ra file CSV cho 7 chế độ ăn
├── module4_outputs/                    # Đầu ra công thức và nhãn thương mại
├── module5_outputs/                    # Kết quả phân cụm & danh sách thực phẩm bẫy
└── ml_advanced_outputs/                # Nhật ký hội thoại RAG Chatbot tích hợp điểm Hybrid

```

## Công Nghệ Sử Dụng
- Ngôn ngữ lõi: Python 3.8+
- Xử lý dữ liệu toán học: Pandas, NumPy
- Trực quan hóa Business Intelligence: Power BI Desktop
- Machine Learning: Scikit-learn (IsolationForest, KMeans, StandardScaler, NearestNeighbors, XGBClassifier, MultiOutputClassifier)
- Xử lý chuỗi văn bản: difflib (Fuzzy Matching)
- Định lượng lưu trữ: CSV (Cấu trúc bảng), TXT (Nhật ký phân tích hệ thống)

## Hướng Dẫn Cài Đặt & Chạy Hệ Thống

### 1. Chuẩn bị môi trường & Cài đặt thư viện
```bash

git clone <your-repo-url>
cd Nutrition-Intelligence-System

# Cài đặt toàn bộ các thư viện dữ liệu và mô hình thuật toán nâng cao
pip install pandas numpy scikit-learn xgboost requests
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

# Advanced ML: Thực thi toàn bộ pipeline học máy chuyên sâu và chạy thử nghiệm Chatbot RAG
python module_ml_advanced.py
```
## Kết Quả Đầu Ra Thực Tế (Expected Outputs)
Mỗi module sau khi thực thi thành công sẽ tạo lập các thư mục tương ứng chứa:

- module1_outputs/: File top_50_healthy_cws.csv, top_50_highest_nds.csv, và báo cáo top_20_nutrients.txt.

- module2_outputs/: Báo cáo chuyên sâu comparative_insights_report.txt đúc kết chiến lược hành động.

- module3_outputs/: 7 tệp dữ liệu CSV riêng biệt cho 7 chế độ ăn (Ví dụ: top_10_muscle_gain.csv, top_10_keto_diet.csv) cùng báo cáo tổng hợp diet_recommendations_report.txt.

- module4_outputs/: Tệp recipe_nutrition_labels.txt in nhãn năng lượng dạng thương mại cùng các file CSV chi tiết thành phần nguyên liệu đã qua quy đổi khối lượng thô.

- module5_outputs/: Nhật ký phản hồi sinh tự động của bot rag_assistant_log.txt chứng minh khả năng tìm kiếm món ăn thay thế thông minh và tệp detected_anomalies.csv chứa danh sách bẫy dinh dưỡng.

- ml_advanced_outputs/: Gồm 3 file nén mô hình học máy đóng gói (.pkl) sẵn sàng deploy Web API và file nhật ký phản hồi sinh tự động của Chatbot rag_assistant_log.txt chứng minh năng lực Reranking thông minh dựa trên mô hình lai.

## BI Dashboard 

Hệ thống tích hợp một Dashboard báo cáo động trên **Power BI Desktop** nhằm trực quan hóa toàn bộ cơ sở dữ liệu đã chuẩn hóa, biến các chỉ số thuật toán phức tạp từ Python (NDS, CWS, NOVA) thành các Insights hành động có thể tương tác trực tiếp.

### Kiến trúc Giao diện & Các Visual Cốt lõi
### Màn hình 1: Overview & Trend (Góc nhìn Vĩ mô)
![Overview & Trend Dashboard](Overview&Trend.png)

#### Cấu trúc Kiến trúc & Cấu hình Kỹ thuật các Visual:

1. **Khối Bộ lọc Tinh gọn & Thông minh (Cạnh trái):**
   * Hệ thống bộ lọc được tối giản hóa triệt để, tập trung vào bộ lọc chiến lược phân cấp: `main_group` (Nhóm chính) và bộ lọc nguồn gốc cốt lõi `plant_based` (đã được tinh chỉnh nhãn chữ rõ ràng thành hai lựa chọn: **Plant-based** và **Animal-based**).

2. **Dãy Chỉ số Hiệu năng Thực đơn Trung bình (Top KPI Cards):**
   * Hệ thống 4 thẻ đo lường động (Card Visual) được cấu hình chính xác theo hàm toán học **Average (Trung bình cộng)** và tính toán tổng mẫu tự động, giúp phản ánh đúng mật độ dinh dưỡng đại diện cho toàn bộ tệp dữ liệu đang lọc:
     * `Tổng Số Món`: Thống kê tổng số mẫu sản phẩm trong phân khúc phân tích (mặc định: `7,083` món).
     * `Protein TB`: Đánh giá hàm lượng đạm trung bình (`8.60g`).
     * `Chỉ số NDS TB`: Đo lường mật độ dinh dưỡng tổng quát (`34.57`).
     * `Điểm Sức khỏe TB`: Điểm số tổng hợp phản ánh chất lượng sức khỏe (`42.13`).

3. **Visual 1: Tỷ lệ Chế biến giữa Thực phẩm Thực vật và Động vật (100% Stacked Bar Chart):**
   * *Cấu hình trục:* Trục Y (`Y-axis`) phân loại theo nguồn gốc `Food Origin`. Trục X (`X-axis`) tính toán theo tổng mẫu món ăn `Count of description`. Chú giải (`Legend`) phân rã theo nhãn `processing_level` (gồm 4 mức độ: *Minimally processed, Processed, Ultra-processed, Unprocessed*).
   * *Insight hành động:* Biểu đồ chồng 100% cho thấy cơ cấu chế biến tương đồng rõ rệt giữa hai nhóm thực vật và động vật (đều chiếm tỷ lệ lớn ở nhóm *Unprocessed* ~45-46% và nhóm *Processed* ~35%). Giúp người điều hành nhận diện nhanh tỷ lệ bẫy thực phẩm công nghiệp.

4. **Visual 2: So sánh Plant-based vs Animal-based theo Nhóm Thực phẩm (Clustered Bar Chart):**
   * *Cấu hình trục:* Trục Y (`Y-axis`) cố định nhóm nguồn gốc `Food Origin`. Trục X (`X-axis`) chứa đồng thời 3 trường số liệu thực tế bao gồm: `Average of health_score`, `Average of protein_per_100kcal`, và `Average of nds`.
   * *Giải pháp Kỹ thuật:* Trục X được đưa về dạng giá trị thực tế (**No Calculation**) giúp các thanh co giãn dài ngắn khác nhau một cách trực quan, kết hợp bật **Data Labels** hiển thị trực tiếp con số cụ thể trên đầu thanh (Ví dụ: Điểm sức khỏe của Plant-based đạt `47` vượt trội so với Animal-based là `40`), hỗ trợ so sánh đối chiếu giá trị sinh học trong 2 giây.

5. **Visual 3: Xu hướng Dinh dưỡng theo Mức độ Chế biến (Clustered Column Chart):**
   * *Cấu hình trục:* Trục X (`X-axis`) sắp xếp theo 4 cấp độ can thiệp công nghiệp `processing_level`. Trục Y (`Y-axis`) đo lường tương quan giữa hai chỉ số: `Average of health_score` và `Average of nds`.
   * *Insight hành động:* Biểu đồ đóng vai trò chốt hạ luận điểm phân tích. Các cột đồ thị sụt giảm nghiêm trọng theo tiến trình từ trái qua phải (từ *Minimally processed / Unprocessed* sang *Ultra-processed / Processed*). Đây là bằng chứng trực quan chứng minh cho quy luật: *Sự can thiệp sâu của công nghiệp chế biến tỷ lệ nghịch hoàn toàn với điểm số sức khỏe tự nhiên của thực phẩm*.

### Màn hình 2: Nutritional Profiler (Phân tích Chuyên sâu)
![Nutrition Dashboard](Nutrition.png)
Dashboard được thiết kế theo quy chuẩn Executive Layout (Bộ lọc bên trái, Chỉ số tổng quan ở trên, Biểu đồ phân tích chuyên sâu ở trung tâm):

1. **Thanh Điều hướng & Khối Bộ lọc Thông minh (Cạnh trái):**
   - Tích hợp 5 Slicers đa tầng cho phép lọc chéo toàn diện: `main_group` (Nhóm chính), `sub_group` (Nhóm phụ), `cluster_name` (Phân cụm AI), `nova_level` (Mức độ chế biến) và bộ lọc nhãn lối sống nguồn gốc thực vật `plant_based`.
  
2. **Dãy Chỉ số Hiệu năng Chính (Top KPI Cards):**
   - Hệ thống 6 thẻ đo lường động hiển thị các giá trị trọng yếu của tập dữ liệu đang lọc: **Tổng số mẫu thực phẩm**, Giá trị trung bình của **Đạm (g)**, **NDS (Mật độ dinh dưỡng)**, **Health Score (Điểm sức khỏe)**, **Calo (kcal)** và **Sodium (mg)**.

3. **Hồ sơ Phân bổ Thành phần Dinh dưỡng (Main Stacked Column Chart - Dưới cùng):**
   - **Tính năng Drill-down Trọng tâm:** Trực quan hóa cấu trúc dinh dưỡng đa lượng bao gồm `Protein (g)`, `Carbohydrate (g)`, và `Lipid (g)` đồng bộ theo phân cấp từ `main_group` xuống từng `sub_group`.
   - **Tích hợp Vi chất Ẩn (Tooltip Embedding):** Hàm lượng vi chất **Sodium (mg)** được nhúng trực tiếp vào ô Tooltips. Giải pháp kỹ thuật này giúp giữ nguyên tỷ lệ đồ thị (tránh lệch thước đo giữa Gram và Milligram) nhưng vẫn bóc tách được phân bố vi chất chi tiết khi người dùng rà chuột qua từng cột dữ liệu sau khi khoan sâu (Drill-down).

4. **So sánh Cân bằng Carbohydrate Đặc biệt (Clustered Bar Chart - Giữa):**
   - Biểu đồ thanh cụm nằm ngang so sánh trực diện hai yếu tố đối lập: **Chất xơ (Fiber)** (Yếu tố tích cực) và **Đường tổng số (Sugar)** (Yếu tố cần hạn chế) trung bình của các nhóm, giúp nhận diện nhanh chất lượng carbohydrate của thực phẩm.

5. **Giám sát Mức độ Siêu chế biến (Donut Chart - Góc phải):**
   - Biểu đồ bánh chỉ rõ tỷ lệ phân bổ số lượng thực phẩm dựa trên thang đo **NOVA Level (1-4)**, giúp kiểm soát trực quan bẫy thực phẩm công nghiệp siêu chế biến trong hệ thống.

## Key Findings

Từ việc kết hợp giữa phân tích dữ liệu vĩ mô trên Power BI và các thuật toán chuyên sâu trên Python, hệ thống đã trích xuất được các phát hiện chiến lược sau:

### Insights từ Góc nhìn Vĩ mô (Power BI Overview)
* **Quy mô dữ liệu sinh học:** Hệ thống đã chuẩn hóa và phân tích thành công **7,083 mẫu thực phẩm** từ cơ sở dữ liệu USDA, đạt hàm lượng Đạm trung bình toàn hệ thống là **8.60g**, mật độ dinh dưỡng (NDS) trung bình đạt **34.57** và Điểm sức khỏe (Health Score) trung bình đạt **42.13**.
* **Ưu thế tuyệt đối của Plant-based:** Thực phẩm có nguồn gốc thực vật (`Plant-based`) sở hữu Điểm sức khỏe trung bình vượt trội (**47 điểm**) so với nhóm thực phẩm có nguồn gốc động vật (`Animal-based` đạt **40 điểm**). Đồng thời chỉ số sức khỏe tổng hợp (CWS) của nhóm thực vật luôn duy trì ở ngưỡng an toàn và lành mạnh hơn.
* **Bẫy thực phẩm công nghiệp:** Cấu trúc phân bổ chế biến cho thấy một thực trạng đáng báo động khi tỷ lệ thực phẩm siêu chế biến (`Ultra-processed`) và chế biến sâu (`Processed`) chiếm đến hơn **35%** trong tổng số mẫu ở cả hai nguồn Động vật và Thực vật. 

### Insights về Mức độ Chế biến & Vi chất (NOVA & Nutritional Profiler)
* **Quy luật sụt giảm dinh dưỡng:** Kết quả trực quan hóa chứng minh thực phẩm thuộc nhóm siêu chế biến (**NOVA 4**) có mật độ dinh dưỡng (NDS) và điểm sức khỏe thấp nhất toàn hệ thống. Sự can thiệp sâu của công nghiệp chế biến tỷ lệ nghịch hoàn toàn với giá trị sinh học tự nhiên.
* **Tương quan Carbohydrate dị biệt:** Qua biểu đồ đối chiếu, nhóm rau xanh (`Leafy Greens`) đạt mật độ chất xơ (`Fiber`) tối ưu và lượng đường tổng số (`Sugar`) tối thiểu. Ngược lại, nhóm thực phẩm chế biến sẵn bộc lộ rõ "bẫy dinh dưỡng" khi tỷ lệ Đường vọt lên gấp nhiều lần lượng Chất xơ nạp vào.
* **Giá trị từ Fortified Foods:** Các thực phẩm bổ sung vi chất (`Fortified foods`) dù qua chế biến nhưng nhờ can thiệp vi chất chủ động đã giúp cải thiện đáng kể chỉ số mật độ dinh dưỡng NDS so với nhóm không bổ sung (`Non-fortified`).

