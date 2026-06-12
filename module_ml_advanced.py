import os
import warnings
import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.multioutput import MultiOutputClassifier
from xgboost import XGBClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import NearestNeighbors

warnings.filterwarnings('ignore')
print("🚀 Khởi chạy Pipeline Dinh dưỡng nâng cấp (Bản ổn định cao)...")

# 1. ĐỌC & LÀM SẠCH DỮ LIỆU
if not os.path.exists("food_cleaned.csv"):
    print("❌ Không tìm thấy file 'food_cleaned.csv'. Vui lòng kiểm tra lại đường dẫn.")
    exit()

df = pd.read_csv("food_cleaned.csv")
features = ['calories', 'protein', 'carbohydrate', 'fat_total_lipid', 'fiber', 'sugar_total', 'sodium']
df[features] = df[features].fillna(0).astype(float)
os.makedirs("ml_advanced_outputs", exist_ok=True)

# Chuẩn hóa dữ liệu MỘT LẦN DUY NHẤT cho toàn bộ hệ thống
global_scaler = StandardScaler()
X_scaled_all = global_scaler.fit_transform(df[features])

# =========================================================================
# MODULE 3.1: HEALTHY CLASSIFICATION
# =========================================================================
def label_healthy_score(row):
    score = 0
    if row['fiber'] > 2.5: score += 1
    if row['protein'] > 15: score += 1
    if row['sugar_total'] > 15: score -= 1  # Tách riêng để phạt nặng món vừa béo vừa ngọt
    if row['fat_total_lipid'] > 20: score -= 1
    if row['sodium'] > 400: score -= 1
    return 2 if score >= 1 else (0 if score <= -1 else 1)

df['health_label'] = df.apply(label_healthy_score, axis=1)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled_all, df['health_label'], test_size=0.2, random_state=42, stratify=df['health_label']
)

xgb_health_model = XGBClassifier(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42, eval_metric='mlogloss')
xgb_health_model.fit(X_train, y_train)

# =========================================================================
# MODULE 3.2: DIET TYPE MULTI-LABEL (Tối ưu hóa an toàn tính toán)
# =========================================================================
fat_calories = df['fat_total_lipid'] * 9
df['Diet_Keto'] = np.where(
    df['calories'] > 0,
    ((fat_calories / df['calories'] > 0.7) & (df['carbohydrate'] < 20)).astype(int),
    0
)
df['Diet_Low_Sodium'] = (df['sodium'] < 140).astype(int)
df['Diet_Diabetes_Friendly'] = ((df['sugar_total'] < 5) & (df['fiber'] > 2)).astype(int)
df['Diet_Muscle_Gain'] = (df['protein'] > 20).astype(int)

diet_targets = ['Diet_Keto', 'Diet_Low_Sodium', 'Diet_Diabetes_Friendly', 'Diet_Muscle_Gain']
Y_diet = df[diet_targets]

X_train_d, X_test_d, Y_train_d, Y_test_d = train_test_split(X_scaled_all, Y_diet, test_size=0.2, random_state=42)

forest = RandomForestClassifier(n_estimators=100, random_state=42)
multi_label_model = MultiOutputClassifier(forest, n_jobs=-1)
multi_label_model.fit(X_train_d, Y_train_d.values) # Ép kiểu .values để đồng bộ mảng NumPy tránh lỗi Index lệch pha

# =========================================================================
# MODULE 3.3 & 3.4: NEAREST NEIGHBORS & CHATBOT CORE LOGIC
# =========================================================================
nn_model = NearestNeighbors(n_neighbors=30, metric='cosine')
nn_model.fit(X_scaled_all)

# Lưu trữ cấu phần phục vụ Web API deploy sau này
joblib.dump(xgb_health_model, "ml_advanced_outputs/xgb_health.pkl")
joblib.dump(multi_label_model, "ml_advanced_outputs/multi_label_diet.pkl")
joblib.dump(global_scaler, "ml_advanced_outputs/scaler.pkl")

def advanced_chatbot_brain(user_query, target_diet_goal=None):
    query_lower = user_query.lower()
    keyword_map = {
        "thịt bò": "beef", "ức gà": "chicken", "cá": "fish",
        "trứng": "egg", "cơm": "rice", "thịt heo": "pork"
    }
    
    matched_keyword = None
    for key, val in keyword_map.items():
        if key in query_lower:
            matched_keyword = val
            break
            
    if not matched_keyword:
        return "🤖 Xin lỗi, hệ thống chưa nhận diện được từ khóa thực phẩm chính (ví dụ: thịt bò, ức gà, cơm...)."

    matches = df[df['description'].str.lower().str.contains(matched_keyword, na=False)].copy()
    if matches.empty:
        return f"🤖 Không tìm thấy thực phẩm nào khớp với từ khóa '{matched_keyword}'."
        
    base_food = matches.loc[matches['description'].str.len().idxmin()]
    base_idx = base_food.name
    
    base_vector = X_scaled_all[base_idx].reshape(1, -1)
    
    # Predict thực phẩm gốc bằng mô hình đã huấn luyện
    health_pred = xgb_health_model.predict(base_vector)[0]
    health_status = ["Unhealthy ❌", "Neutral ⚖️", "Healthy ✔️"][health_pred]
    
    diet_pred = multi_label_model.predict(base_vector)[0]
    diets_suitable = [diet_targets[i].replace("Diet_", "") for i, val in enumerate(diet_pred) if val == 1]
    diets_str = ", ".join(diets_suitable) if diets_suitable else "General Diet"
    
    # Tìm kiếm Content-based (Giai đoạn 1: Retrieval)
    distances, indices = nn_model.kneighbors(base_vector, n_neighbors=25)
    candidate_indices = [idx for idx in indices[0] if idx != base_idx]
    
    if not candidate_indices:
        return "🤖 Đã tìm thấy món ăn gốc, nhưng kho lưu trữ thiếu ứng viên lân cận để thực hiện thay thế."
        
    candidates = df.iloc[candidate_indices].copy()
    candidates_scaled = X_scaled_all[candidates.index]
    
    # Chấm điểm kết hợp (Giai đoạn 2: Reranking)
    candidates['pred_health'] = xgb_health_model.predict(candidates_scaled)
    
    if target_diet_goal and f"Diet_{target_diet_goal}" in diet_targets:
        diet_idx = diet_targets.index(f"Diet_{target_diet_goal}")
        pred_diets = multi_label_model.predict(candidates_scaled)
        candidates['diet_match'] = pred_diets[:, diet_idx]
        candidates['hybrid_score'] = candidates['pred_health'] * 2.0 + candidates['diet_match'] * 3.0
    else:
        candidates['hybrid_score'] = candidates['pred_health'] * 1.0
        
    recommended_food = candidates.sort_values(by=['hybrid_score', 'calories'], ascending=[False, True]).iloc[0]
    
    # --- ĐÃ SỬA: Đưa phép nhân chuỗi vào trong biểu thức {} của F-string để tránh lỗi nhân ngầm định ---
    response = (
        f"╔════════════════════════════════════════════════════════════╗\n"
        f" 🤖 AI NUTRITION COACHING HUB \n"
        f"╚════════════════════════════════════════════════════════════╝\n"
        f"💬 Câu hỏi: \"{user_query}\"\n"
        f"🥩 Món ăn gốc: {base_food['description']}\n"
        f"📊 Trạng thái (XGBoost): {health_status} | 🏷️ Phù hợp chế độ: {diets_str}\n"
        f"{'─' * 60}\n"
        f"🌟 ĐỀ XUẤT THAY THẾ TỐI ƯU (Hybrid Engine):\n"
        f" ➤ Món gợi ý: {recommended_food['description']}\n"
        f" ➤ Calo: {recommended_food['calories']:.1f} kcal | Protein: {recommended_food['protein']:.1f}g\n"
        f"╚════════════════════════════════════════════════════════════╝\n"
    )
    return response

if __name__ == "__main__":
    print("\n🤖 Đang tiến hành kiểm tra kịch bản kiểm thử trợ lý thông minh...")
    test_scenarios = [
        ("Món thịt bò hầm có tốt không?", "Muscle_Gain"),
        ("Tôi muốn thay thế cơm trắng bằng món ăn lành mạnh hơn?", "Diabetes_Friendly")
    ]
    
    log_file = "ml_advanced_outputs/rag_assistant_log.txt"
    with open(log_file, "w", encoding="utf-8") as f:
        f.write("=================================================================\n")
        f.write("📝 NHẬT KÝ HỆ THỐNG TRỢ LÝ DINH DƯỠNG HYBRID RAG NÂNG CAO\n")
        f.write("=================================================================\n\n")
        
        for query, goal in test_scenarios:
            output = advanced_chatbot_brain(query, target_diet_goal=goal)
            print(output)
            f.write(output + "\n")
            
    print(f"✅ Quá trình thực thi hoàn tất! Tệp nhật ký lưu trữ tại: '{log_file}'")