""" Bài 1: (2đ) Phân tích phân phối dữ liệu 
Sử dụng dataset từ Kaggle hoặc dataset mẫu 
- Chọn ít nhất 3 thuộc tính số trong dataset 
- Vẽ các biểu đồ sau: 
- Histogram: plt.hist(df[feature], bins=20) - Density Plot (KDE):  
sns.kdeplot(df[feature], label=feature, fill=True) 
- Boxplot: sns.boxplot(data=df[features]) 
- So sánh các biểu đồ và phân tích đặc điểm phân phối dữ liệu """

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\FPT Polytechnic\ITA106\ITA106_Lab_2.csv")
print(df.head())

plt.hist(df['dien_tich'], bins=10, color='skyblue', edgecolor='black')
plt.title("Histogram của diện tích")
plt.xlabel("Giá trị của diện tích")
plt.ylabel("Tần suất")
plt.show()

plt.hist(df['gia'], bins=10, color='skyblue', edgecolor='black')
plt.title("Histogram của giá")
plt.xlabel("Giá trị cua giá")
plt.ylabel("Tần suất")
plt.show()

plt.hist(df['so_phong'], bins=10, color='skyblue', edgecolor='black')
plt.title("Histogram của số phòng")
plt.xlabel("Giá trị của số phòng")
plt.ylabel("Tần suất")
plt.show()


plt.boxplot(df['dien_tich'], patch_artist=True)
plt.title("Boxplot của diện tích")
plt.ylabel("Diện tích")
plt.show()


plt.boxplot(df['gia'], patch_artist=True)
plt.title("Boxplot của giá")
plt.ylabel("Giá")
plt.show()


plt.boxplot(df['so_phong'], patch_artist=True)
plt.title("Boxplot của số phòng")
plt.ylabel("Số phòng")
plt.show()

"""Histogram
- Mục đích: Hiển thị phân phối tần suất của dữ liệu số.
- Đặc điểm:
- Chia dữ liệu thành các khoảng (bins).
- Cho thấy dữ liệu tập trung ở vùng nào, có dạng phân phối gì (chuông, lệch trái/phải…).
- Dễ nhận ra hình dạng phân phối .
- Ví dụ: Histogram diện tích cho thấy nhiều diện tích xuất hiện trong khoảng 50-200m2

Boxplot
- Mục đích: Tóm tắt dữ liệu bằng thống kê mô tả (median, quartiles, outliers).
- Đặc điểm:
- Đường giữa hộp: median (trung vị).
- Cạnh hộp: Q1 và Q3 (25% và 75%).
- Whiskers: phạm vi dữ liệu không phải outlier.
- Các điểm rời: outliers.
- Ví dụ: Boxplot diện tích cho thấy median là 95, có vài diện tích rất lớn (outlier).
"""

#==================================================================================

"""Bài 2: (2đ) Phân tích dữ liệu tài chính 
Thu thập dữ liệu giá cổ phiếu từ Yahoo Finance 
- Chọn một mã cổ phiếu (ví dụ: Apple, Tesla) 
import yfinance as yf 
ticker = "AAPL" 
- Thu thập dữ liệu giá cổ phiếu trong ít nhất 2 năm 
stock = yf.download(ticker, start="2022-01-01", end="2024-01-01") 
stock.head() 
- Vẽ các biểu đồ: 
- Line Chart cho giá đóng cửa 
- Moving Average (trung bình động) 
stock["MA50"] = stock["Close"].rolling(window=50).mean() 
stock["MA200"] = stock["Close"].rolling(window=200).mean() 
- Phân tích xu hướng tăng hoặc giảm của cổ phiếu """

import yfinance as yf
import pandas as pd

ticker = "AAPL"
stock = yf.download(ticker, start="2022-01-01", end="2024-01-01")
print(stock.head()) 
output_file = "AAPL_stock_data.xlsx"


plt.figure(figsize=(12,6))
plt.plot(stock.index, stock['Close'], label="Giá đóng cửa", color="blue")

plt.title("Biểu đồ giá đóng cửa cổ phiếu AAPL (2022-2024)")
plt.xlabel("Ngày")
plt.ylabel("Giá đóng cửa (USD)")
plt.legend()

plt.show()

stock["MA50"] = stock["Close"].rolling(window=50).mean() 
stock["MA200"] = stock["Close"].rolling(window=200).mean()
print(stock["MA50"])
print(stock["MA200"])

"""
Trong giai đoạn 2022–2024,
cổ phiếu Apple (AAPL) nhìn chung có xu hướng tăng,
với mức tăng khoảng 45% trong vòng 1 năm gần đây.
Tuy nhiên, xu hướng này không hoàn toàn tuyến tính:
có những giai đoạn điều chỉnh giảm ngắn hạn, 
nhưng triển vọng dài hạn vẫn được các nhà phân tích đánh giá tích cực.

- 2022–2023: Apple trải qua biến động do lạm phát và chính sách lãi suất của Fed, nhưng vẫn giữ mức giá ổn định quanh $130–$170.
- 2023–2024: Giá cổ phiếu phục hồi mạnh, vượt mốc $190 vào cuối 2023 và tiếp tục tăng trong 2024.
- Tính đến 2024: Apple đạt mức tăng trưởng ~45% trong vòng 1 năm, phản ánh niềm tin của thị trường vào doanh thu và lợi nhuận ổn định.

Phân tích xu hướng
- Tăng trưởng doanh thu và lợi nhuận: Apple báo cáo doanh thu năm 2025 đạt 416 tỷ USD, tăng từ 391 tỷ USD năm 2024. EPS cũng tăng từ 6.08 lên 7.46.
- Triển vọng tích cực: Các nhà phân tích dự báo EPS tiếp tục tăng lên 8.75 trong năm 2026, với mức tăng trưởng lợi nhuận ~17%.
- Đánh giá của chuyên gia: Trung bình 48 nhà phân tích đưa ra khuyến nghị “Buy”, với giá mục tiêu trung bình $310.51, cao hơn mức hiện tại (~$306)


"""
#====================================================================================

"""Bài 3: (2đ) Phát hiện Outliers bằng Boxplot 
- Chọn một dataset có dữ liệu số 
- Vẽ Boxplot cho từng thuộc tính 
- Xác định các giá trị outliers 
- Giải thích ý nghĩa của các giá trị bất thường """

df = pd.read_csv(r"C:\FPT Polytechnic\ITA106\ITA106_Lab_2_Ecommerce.csv")
print(df.head(10))

plt.figure(figsize=(12,6))
df[['price', 'quantity', 'rating']].boxplot()
plt.title("Boxplot cho các thuộc tính số")
plt.show()

" Các giá trị outliers la 5000, 10000"
"""Trong boxplot của price, những giá trị bất thường (outliers) chính là các điểm nằm ngoài khoảng whiskers 
(ngoài phạm vi từ Q1 − 1.5×IQR đến Q3 + 1.5×IQR).
Ý nghĩa của chúng trong dữ liệu thương mại điện tử có thể là:
-  Giá bằng 0: thường là dữ liệu nhập sai, sản phẩm khuyến mãi đặc biệt, hoặc lỗi hệ thống. Ví dụ bạn thấy ở dòng số 5 có price = 0.
- Giá rất cao: có thể là sản phẩm cao cấp, hàng hiếm, hoặc cũng có khả năng nhập sai dữ liệu (ví dụ thêm nhầm số 0).
- Giá thấp bất thường: có thể là hàng giảm giá mạnh, hàng lỗi, hoặc dữ liệu không hợp lệ.
"""
#====================================================================================
"""Bài 4: (2đ) Phân tích mối quan hệ giữa các thuộc tính 
- Tính ma trận tương quan (correlation matrix) 
corr_matrix = df.corr() 
corr_matrix 
- Trực quan hóa bằng heatmap 
sns.heatmap( 
corr_matrix, 
annot=True, 
cmap="coolwarm" 
) 
- Xác định các cặp biến có tương quan cao
"""
import seaborn as sns
corr_matrix = df.corr(numeric_only=True) 
print(corr_matrix )

plt.figure(figsize=(8,6))
sns.heatmap(
    corr_matrix,
    annot=True,        
    cmap="coolwarm",  
    fmt=".2f"        
)
plt.title("Heatmap ma trận tương quan")
plt.show()

