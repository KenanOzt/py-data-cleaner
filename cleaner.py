import pandas as pd
import argparse
import sys
import os
import json

# PROTOCOL ZERO: DATA CLEANING UTILITY
# Developer: KenanOzt
# Description: CLI Tool to clean Excel/CSV data and convert to JSON

def setup_arguments():
    """Terminal argümanlarını yapılandırır."""
    parser = argparse.ArgumentParser(description="Professional Data Cleaner & Converter")
    parser.add_argument('--input', '-i', type=str, required=True, help="Giriş dosyasının yolu (.xlsx veya .csv)")
    parser.add_argument('--output', '-o', type=str, required=True, help="Çıkış dosyasının yolu (.json)")
    return parser.parse_args()

def clean_dataframe(df):
    """
    Veri temizleme işlemlerini uygular:
    1. Tamamen boş satırları siler.
    2. Metinlerdeki gereksiz boşlukları (strip) temizler.
    3. Kolon isimlerini standartlaştırır (Lower case + Snake case).
    """
    initial_rows = len(df)
    
    # Boş satır temizliği
    df = df.dropna(how='all')
    
    # String temizliği (Whitespace removal)
    df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)
    
    # Kolon standardizasyonu (Örn: "Ad Soyad" -> "ad_soyad")
    df.columns = [str(c).strip().lower().replace(' ', '_') for c in df.columns]
    
    deleted_rows = initial_rows - len(df)
    print(f"[INFO] Temizlik Raporu: {deleted_rows} adet boş/çöp satır silindi.")
    
    return df

def main():
    args = setup_arguments()
    
    # Dosya varlık kontrolü
    if not os.path.exists(args.input):
        print(f"[ERROR] Dosya bulunamadı: {args.input}")
        sys.exit(1)

    try:
        print(f"[STATUS] Dosya okunuyor: {args.input}...")
        
        # Dosya uzantısına göre okuma
        if args.input.endswith('.csv'):
            df = pd.read_csv(args.input)
        elif args.input.endswith(('.xls', '.xlsx')):
            df = pd.read_excel(args.input)
        else:
            print("[ERROR] Desteklenmeyen format. Sadece .csv ve .xlsx")
            sys.exit(1)

        # Temizleme Motoru
        cleaned_df = clean_dataframe(df)

        # JSON Çıktısı
        print(f"[STATUS] JSON formatına çevriliyor...")
        cleaned_df.to_json(args.output, orient='records', force_ascii=False, indent=4)
        
        print(f"[SUCCESS] İşlem Başarılı! Çıktı: {args.output}")

    except Exception as e:
        print(f"[CRITICAL ERROR] Bir hata oluştu: {str(e)}")

if __name__ == "__main__":
    main()