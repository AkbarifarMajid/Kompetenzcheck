# services/csv_exporter.py
# EN: Clear CSV export with better column names
# FA: خروجی CSV شفاف‌تر با نام ستون‌های بهتر

import csv
from datetime import datetime

class CsvExporter:
    def save_statistics(self, stats, filename="lotto_stats.csv"):
        total = sum(stats.values())

        file = open(filename, mode="w", newline="", encoding="utf-8")
        writer = csv.writer(file)

        # clearer column names
        writer.writerow(["CorrectNumbers", "Frequency", "Percentage"])

        for m in range(7):  # 0..6
            freq = stats.get(m, 0)
            percent = (freq / total * 100) if total > 0 else 0
            writer.writerow([m, freq, f"{percent:.2f}%"])

        writer.writerow([])
        writer.writerow(["TotalRounds", total])
        writer.writerow(["SavedAt", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])

        file.close()
