import pandas as pd

def clean_excel(input_file, output_file):
    print(f"جاري قراءة الملف: {input_file}")
    # قراءة ملف الإكسيل
    df = pd.read_excel(input_file)
    
    # 1. مسح الصفوف الفاضية
    df.dropna(how='all', inplace=True)
    
    # 2. مسح المسافات الزيادة من النصوص
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip()
        
    # 3. حفظ الملف الجديد
    df.to_excel(output_file, index=False)
    print(f"تم تنظيف الملف وحفظه باسم: {output_file}")

# تجربة السكريبت
if __name__ == "__main__":
    # هنفترض إن عندك ملف اسمه data.xlsx
    # clean_excel("data.xlsx", "clean_data.xlsx")
    print("السكريبت جاهز للاستخدام!")