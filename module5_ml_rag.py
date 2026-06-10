import pandas as pd
import warnings
import os
from sklearn.ensemble import IsolationForest
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors

warnings.filterwarnings('ignore')

print("🚀 Khởi động Module 5: Machine Learning & RAG Chatbot Integration...")

# =========================================================================
# 1. ĐỌC VÀ CHUẨN BỊ DỮ LIỆU
# =========================================================================
if not os.path.exists("food_cleaned.csv"):
    print("❌ Không tìm thấy file 'food_cleaned.csv'. Vui lòng chạy các module trước!")
    exit()

df = pd.read_csv("food_cleaned.csv")
print(f"📊 Đã tải dữ liệu thành công: {df.shape[0]:,} dòng.")

os.makedirs("module5_outputs", exist_ok=True)

# Features quan trọng
features = ['calories', 'protein', 'carbohydrate', 'fat_total_lipid', 
            'fiber', 'sugar_total', 'sodium']

df_ml = df.copy()
df_ml[features] = df_ml[features].fillna(0)

# Chuẩn hóa dữ liệu
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df_ml[features])

print("✅ Dữ liệu đã được chuẩn hóa cho Machine Learning.")

# =========================================================================
# 2. ANOMALY DETECTION - Isolation Forest
# =========================================================================
print("\n🔍 Đang chạy Isolation Forest phát hiện thực phẩm bất thường...")

iso_forest = IsolationForest(contamination=0.05, random_state=42)
df_ml['anomaly_score'] = iso_forest.fit_predict(X_scaled)

anomalies = df_ml[df_ml['anomaly_score'] == -1]

danger_traps = anomalies[
    (anomalies['calories'] > df_ml['calories'].mean()) &
    ((anomalies['sugar_total'] > df_ml['sugar_total'].mean() * 1.5) |
     (anomalies['sodium'] > df_ml['sodium'].mean() * 1.5))
]

danger_traps[['description'] + features].head(15).to_csv("module5_outputs/detected_anomalies.csv", index=False)

print(f"⚠️ Phát hiện {anomalies.shape[0]} thực phẩm dị biệt.")
print(f"🚨 Đã lưu {len(danger_traps)} thực phẩm 'bẫy dinh dưỡng'.")

# =========================================================================
# 3. CLUSTERING - K-Means
# =========================================================================
print("\n🤖 Đang phân cụm thực phẩm bằng K-Means...")

k_groups = 6
kmeans = KMeans(n_clusters=k_groups, init='k-means++', random_state=42, n_init=10)
df_ml['food_cluster'] = kmeans.fit_predict(X_scaled)

df_ml[['description', 'food_cluster'] + features].to_csv("module5_outputs/food_clusters.csv", index=False)

print(f"✅ Hoàn thành phân cụm thành {k_groups} nhóm Food Archetypes.")

# =========================================================================
# 4. FOOD VECTOR DATABASE & RAG CHATBOT
# =========================================================================
print("\n🧠 Xây dựng Food Vector Database...")

nn_model = NearestNeighbors(n_neighbors=50, metric='cosine')
nn_model.fit(X_scaled)

def rag_nutrition_assistant(user_query):
    """Trợ lý dinh dưỡng RAG thông minh"""
    print(f"\n💬 Người dùng hỏi: '{user_query}'")
    
    query_lower = user_query.lower()
    
    # Từ điển từ khóa (có thể mở rộng sau)
    keyword_map = {
        "thịt bò": "beef", "beef": "beef",
        "ức gà": "chicken", "gà": "chicken", "chicken": "chicken",
        "cá": "fish", "fish": "fish",
        "trứng": "egg", "egg": "egg",
        "cơm": "rice", "rice": "rice",
        "thịt heo": "pork", "pork": "pork"
    }
    
    target_ingredient = None
    for key, value in keyword_map.items():
        if key in query_lower:
            target_ingredient = value
            break
    
    if not target_ingredient:
        return "🤖 Xin lỗi, hiện tôi chỉ hỗ trợ gợi ý thay thế cho một số thực phẩm chính (thịt bò, ức gà, cá, trứng, cơm...). Hãy thử hỏi cụ thể hơn!"

    # Tìm thực phẩm gốc - Lấy món có độ dài tên gần nhất để chính xác hơn
    desc_lower = df_ml['description'].str.lower()
    matches = df_ml[desc_lower.str.contains(target_ingredient, na=False)].copy()
    
    if matches.empty:
        return f"🤖 Không tìm thấy thực phẩm liên quan đến '{target_ingredient}' trong cơ sở dữ liệu."
    
    # Chọn món có tên ngắn nhất (thường là tên chuẩn)
    base_food = matches.loc[matches['description'].str.len().idxmin()]
    base_idx = base_food.name
    base_vector = X_scaled[base_idx].reshape(1, -1)
    
    # Vector Search
    distances, indices = nn_model.kneighbors(base_vector, n_neighbors=80)
    candidates = df_ml.iloc[indices[0]].copy()
    
    # Lọc thay thế tối ưu
    replacement_options = candidates[
        (candidates['food_cluster'] == base_food['food_cluster']) &
        (candidates['fat_total_lipid'] <= base_food['fat_total_lipid'] * 0.85) &
        (candidates['protein'] >= base_food['protein'] * 0.75) &
        (candidates.index != base_idx)
    ]
    
    response = f"🤖 TRỢ LÝ DINH DƯỠNG AI - HỆ THỐNG RAG\n"
    response += f"🔍 Yêu cầu: {user_query}\n"
    response += f"🥩 Thực phẩm gốc: {base_food['description']}\n"
    response += f"📊 Chỉ số: {base_food['calories']:.1f} kcal | Protein: {base_food['protein']:.1f}g | Fat: {base_food['fat_total_lipid']:.1f}g\n"
    response += "-" * 90 + "\n\n"
    
    if not replacement_options.empty:
        best = replacement_options.iloc[0]
        fat_reduction = base_food['fat_total_lipid'] - best['fat_total_lipid']
        response += f"🌟 GỢI Ý THAY THẾ TỐI ƯU:\n"
        response += f"   • {best['description']}\n"
        response += f"   • Calories : {best['calories']:.1f} kcal\n"
        response += f"   • Protein  : {best['protein']:.1f}g\n"
        response += f"   • Fat      : {best['fat_total_lipid']:.1f}g (↓ {fat_reduction:.1f}g)\n"
        response += f"   • Cùng nhóm: Archetype {best['food_cluster']}\n"
    else:
        # Fallback
        fallback = candidates[
            (candidates['food_cluster'] == base_food['food_cluster']) &
            (candidates.index != base_idx)
        ]
        if not fallback.empty:
            fb = fallback.iloc[0]
            response += f"ℹ️ Không tìm thấy món giảm béo mạnh, đây là lựa chọn tương đồng nhất:\n"
            response += f"   • {fb['description']}\n"
            response += f"   • Calories: {fb['calories']:.1f} | Protein: {fb['protein']:.1f}g | Fat: {fb['fat_total_lipid']:.1f}g\n"
        else:
            response += "⚠️ Không tìm thấy lựa chọn thay thế phù hợp trong cùng nhóm dinh dưỡng."
    
    return response


# =========================================================================
# THỬ NGHIỆM
# =========================================================================
test_queries = [
    "Tôi muốn tìm một món thay thế thịt bò hầm nhưng ít chất béo bão hòa hơn",
    "Thay thế ức gà bằng cái gì ít calo hơn?",
    "Có thực phẩm nào thay cơm trắng tốt cho người tập gym không?",
    "Tôi muốn thay thịt heo bằng món ít béo hơn"
]

print("\n🤖 Đang chạy mô phỏng RAG Chatbot...")

with open("module5_outputs/rag_assistant_log.txt", "w", encoding="utf-8") as f:
    f.write("=================================================================\n")
    f.write("📝 NHẬT KÝ HỆ THỐNG TRỢ LÝ DINH DƯỠNG RAG\n")
    f.write("=================================================================\n\n")
    
    for query in test_queries:
        response = rag_nutrition_assistant(query)
        print(response)
        f.write(response + "\n" + "="*90 + "\n\n")

print("\n💾 Đã lưu log RAG thành công!")
print("📁 Kết quả nằm trong thư mục: module5_outputs/")
print("\n🎉 MODULE 5 HOÀN THÀNH!")