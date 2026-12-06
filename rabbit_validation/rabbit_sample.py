import json
import random


random.seed(42)
with open('../rabbit_results.jsonl', 'r', encoding='utf-8') as file:
    with open('rabbit_sample', 'a') as sample_file:
        unknown_count = 0
        unknown_list = []

        for line in file:
            result = json.loads(line)

            if result['user_type'] == 'Unknown':
                unknown_count += 1
                unknown_list.append(result['author'])
        sample_list = random.sample(unknown_list, 344)
        for sample in sample_list:
            sample_file.write(f"{sample}\n")