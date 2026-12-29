from dataclasses import dataclass

RI_TABLE = {
    1: 0.0,
    2: 0.0,
    3: 0.58,
    4: 0.90,
    5: 1.12,
    6: 1.24,
    7: 1.32,
    8: 1.41,
    9: 1.45,
    10: 1.49,
}


@dataclass
class SupplierScore:
    name: str
    final_score: float
    rank: int = 0
    is_recommended: bool = False


class MatriksEngine:
    def calculate_weights_and_cr(self, matrix: list[list[float]]) -> dict:
        n = len(matrix)
        if n == 0 or any(len(row) != n for row in matrix):
            raise ValueError("Matriks perbandingan harus berukuran n x n.")

        col_sums = [sum(matrix[r][c] for r in range(n)) for c in range(n)]
        if any(s == 0 for s in col_sums):
            raise ValueError("Jumlah kolom matriks tidak boleh nol.")

        normalized = [
            [matrix[r][c] / col_sums[c] for c in range(n)]
            for r in range(n)
        ]
        weights = [sum(row) / n for row in normalized]

        weighted_sum = [
            sum(matrix[r][c] * weights[c] for c in range(n))
            for r in range(n)
        ]
        lambda_max = sum(weighted_sum[i] / weights[i] for i in range(n)) / n

        if n < 3:
            return {
                "weights": weights,
                "lambda_max": lambda_max,
                "ci": 0.0,
                "cr": 0.0,
                "is_consistent": True,
            }

        ci = (lambda_max - n) / (n - 1)
        ri = RI_TABLE.get(n, 1.49)
        cr = ci / ri if ri else 0.0

        return {
            "weights": weights,
            "lambda_max": lambda_max,
            "ci": ci,
            "cr": cr,
            "is_consistent": cr <= 0.1,
        }


class RankingEngine:
    def rank_suppliers(
        self,
        weights: list[float],
        supplier_values: dict[str, list[float]],
    ) -> list[SupplierScore]:
        scores = []
        for name, values in supplier_values.items():
            if len(values) != len(weights):
                raise ValueError(f"Jumlah nilai kriteria untuk {name} tidak sesuai.")
            total = sum(w * v for w, v in zip(weights, values))
            scores.append(SupplierScore(name=name, final_score=round(total, 4)))

        scores.sort(key=lambda item: item.final_score, reverse=True)
        top_score = scores[0].final_score if scores else None

        for idx, item in enumerate(scores, start=1):
            item.rank = idx
            item.is_recommended = top_score is not None and item.final_score == top_score

        return scores


if __name__ == "__main__":
    sample_matrix = [
        [1.0, 1.0, 2.0],
        [1.0, 1.0, 1.0],
        [0.5, 1.0, 1.0],
    ]
    engine = MatriksEngine()
    ahp_result = engine.calculate_weights_and_cr(sample_matrix)

    suppliers = {
        "Supplier A": [85.75, 85.75, 85.75],
        "Supplier B": [86.00, 86.00, 86.00],
        "Supplier C": [79.75, 79.75, 79.75],
    }
    ranking = RankingEngine().rank_suppliers(ahp_result["weights"], suppliers)

    print("CR:", round(ahp_result["cr"], 4), "| Konsisten:", ahp_result["is_consistent"])
    for r in ranking:
        print(r)
