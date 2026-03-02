from agent.reviewer import review_code
from agent.analyzer import analyze_code
from agent.metric import calculate_score


if __name__ == "__main__":
    file_path = "code.txt"
    with open(file_path, "r") as file:
        code = file.read()
    # review = review_code(code)
    analysis = analyze_code(code)
    print("Code Analysis Feedback:")
    print(analysis)

    metric = calculate_score(analysis)
    print(f"Calculated Metric Score: {metric}")

    review = review_code(code)
    print("Code Review Feedback:")
    print(review)

