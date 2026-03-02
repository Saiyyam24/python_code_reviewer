

def calculate_score(metrics: dict):
    complexity_score = max(0, 100 - metrics["avg_complexity"] * 10)
    maintainability_score = metrics["maintainability_index"]
    size_penalty = max(0, 100 - metrics["total_lines"] * 0.2)

    weighted = (
        complexity_score * 0.4 +
        maintainability_score * 0.4 +
        size_penalty * 0.2
    )

    final_score = int(weighted * 100)  # scale to 10,000

    return min(final_score, 10000)