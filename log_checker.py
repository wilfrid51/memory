import json

def compute_score_sum_and_average(file_path):
    score_sum = 0
    count = 0
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)[0]
                score_sum += record['score']
                count += 1
            except Exception as e:
                print(e)
                continue

    if count == 0:
        avg = 0
    else:
        avg = score_sum / count
    print(count)

    print(f"Sum of scores: {score_sum}")
    print(f"Average of scores: {avg}")

if __name__ == "__main__":
    compute_score_sum_and_average('memory_results.jsonl')