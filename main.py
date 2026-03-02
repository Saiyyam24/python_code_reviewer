import sys
from agent.reviewer import review_code
from agent.analyzer import analyze_code
from agent.metric import calculate_score


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_python_file>")
        print("Example: python main.py code.py")
        sys.exit(1)

    file_path = sys.argv[1]

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            code = file.read()
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    except IOError as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

    analysis = analyze_code(code)
    print("Code Analysis Feedback:")
    for key, value in analysis.items():
        print(f"  {key}: {value}")

    metric = calculate_score(analysis)
    print(f"\nCalculated Metric Score: {metric} / 10000")

    print("\nCode Review Feedback:")
    review = review_code(code)
    print(review)


if __name__ == "__main__":
    main()

