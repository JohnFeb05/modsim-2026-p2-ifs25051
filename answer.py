import pandas as pd
import sys

# Mapping skala ke nilai numerik
scale_to_score = {
    'SS': 6,
    'S': 5,
    'CS': 4,
    'CTS': 3,
    'TS': 2,
    'STS': 1
}

# Mapping nilai numerik ke skala
score_to_scale = {v: k for k, v in scale_to_score.items()}

# Kategori skala
positive_scales = ['SS', 'S']
neutral_scales = ['CS']
negative_scales = ['CTS', 'TS', 'STS']

def main():
    # Baca data kuesioner
    df = pd.read_excel('data_kuesioner.xlsx', sheet_name='Kuesioner')
    
    # Ambil hanya kolom Q1-Q17
    question_cols = [f'Q{i}' for i in range(1, 18)]
    data = df[question_cols].copy()
    
    # Hitung total jawaban (untuk persentase)
    total_answers = data.shape[0] * data.shape[1]  # responden x pertanyaan
    
    # Baca input pertanyaan
    target_question = sys.stdin.readline().strip() if sys.stdin.isatty() else input().strip()
    
    if target_question == "q1":
        # Skala paling banyak dipilih dari keseluruhan data
        all_answers = data.values.flatten()
        counts = pd.Series(all_answers).value_counts()
        most_common = counts.idxmax()
        count_val = counts.max()
        percent = (count_val / total_answers) * 100
        print(f"{most_common}|{count_val}|{percent:.1f}")
    
    elif target_question == "q2":
        # Skala paling sedikit dipilih dari keseluruhan data
        all_answers = data.values.flatten()
        counts = pd.Series(all_answers).value_counts()
        least_common = counts.idxmin()
        count_val = counts.min()
        percent = (count_val / total_answers) * 100
        print(f"{least_common}|{count_val}|{percent:.1f}")
    
    elif target_question in ["q3", "q4", "q5", "q6", "q7", "q8"]:
        # Mapping pertanyaan ke skala target
        scale_map = {
            "q3": "SS",
            "q4": "S",
            "q5": "CS",
            "q6": "CTS",
            "q7": "TS",
            "q8": "STS"  # Catatan: q8 di dokumen sebenarnya untuk TS, tapi ada duplikasi dengan q7
        }
        target_scale = scale_map[target_question]
        
        # Hitung jumlah target_scale per pertanyaan
        counts_per_question = (data == target_scale).sum()
        max_question = counts_per_question.idxmax()
        max_count = counts_per_question.max()
        percent = (max_count / data.shape[0]) * 100  # persen dari total responden
        
        # Format: Qn|jumlah|persen
        print(f"{max_question}|{max_count}|{percent:.1f}")
    
    elif target_question == "q9":
        # Pertanyaan yang memiliki pilihan STS
        sts_counts = (data == 'STS').sum()
        total_responden = data.shape[0]
        results = []
        
        for q in question_cols:
            count = sts_counts[q]
            if count > 0:
                percent = (count / total_responden) * 100
                results.append(f"{q}:{percent:.1f}")
        
        print("|".join(results) if results else "")
    
    elif target_question == "q10":
        # Skor rata-rata keseluruhan pertanyaan
        all_scores = data.replace(scale_to_score).values.flatten()
        avg_score = all_scores.mean()
        print(f"{avg_score:.2f}")
    
    elif target_question == "q11":
        # Pertanyaan dengan skor rata-rata tertinggi
        avg_per_question = data.replace(scale_to_score).mean()
        max_q = avg_per_question.idxmax()
        max_avg = avg_per_question.max()
        print(f"{max_q}:{max_avg:.2f}")
    
    elif target_question == "q12":
        # Pertanyaan dengan skor rata-rata terendah
        avg_per_question = data.replace(scale_to_score).mean()
        min_q = avg_per_question.idxmin()
        min_avg = avg_per_question.min()
        print(f"{min_q}:{min_avg:.2f}")
    
    elif target_question == "q13":
        # Kategorisasi: positif (SS+S), netral (CS), negatif (CTS+TS+STS)
        all_answers = data.values.flatten()
        
        positive_count = sum(1 for ans in all_answers if ans in positive_scales)
        neutral_count = sum(1 for ans in all_answers if ans in neutral_scales)
        negative_count = sum(1 for ans in all_answers if ans in negative_scales)
        
        positive_pct = (positive_count / total_answers) * 100
        neutral_pct = (neutral_count / total_answers) * 100
        negative_pct = (negative_count / total_answers) * 100
        
        print(f"positif={positive_count}:{positive_pct:.1f}|netral={neutral_count}:{neutral_pct:.1f}|negatif={negative_count}:{negative_pct:.1f}")
    
    else:
        print("")

if __name__ == "__main__":
    main()