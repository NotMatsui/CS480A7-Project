import json

with open('labeled_sample.txt', 'r', encoding='utf-8') as file:
    with open('validation_results.json', 'w') as results_file:
        results = {}

        for line in file:
            author, label = line.split()
            results[label] = results.get(label, 0) + 1

        results["bot percentage"] = results["bot"] / 344
        results["unknown percentage"] = results["unknown"] / 344
        results["human percentage"] = results["human"] / 344

        json.dump(results, results_file, indent=4)