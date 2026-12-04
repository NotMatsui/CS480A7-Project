import json
import random

with open("analysis_ready.csv", encoding="utf-8") as f:
    prs = [json.loads(line) for line in f if line.strip()]

prs.sort(key=lambda pr: pr["number"])  # stable input order
sample = random.Random(42).sample(prs, 20)

for pr in sorted(sample, key=lambda pr: pr["number"]):
    print(pr["number"], pr.get("TTFR"), pr.get("commit_delay"))
# 41346 58829.0 [59001.0, 58992.0, 58986.0]
# 41845 66354.0 [67634.0, 67422.0, 67422.0]
# 42042 1578.0 [225.0, 225.0]
# 47473 3372.0 [3392.0]
# 48076 434035.0 [31752.0, 31701.0]
# 48871 825.0 [1532.0]
# 49730 170557.0 [59.0]
# 52524 4605.0 [139.0, 139.0]
# 60612 2917.0 [30.0]
# 61052 510600.0 [396964.0, 396964.0, 26690.0, 26690.0, 26690.0]
# 63065 446.0 [555.0]
# 65945 1019695.0 [42468.0]
# 80022 667859.0 [5239.0]
# 91622 179787.0 [42271.0]
# 95706 1200.0 [133.0]
# 100135 193793.0 []
# 103316 214892.0 [517.0]
# 108504 958.0 [977.0]
# 108859 1839.0 [1965.0, 1964.0, 1963.0, 1963.0, 1963.0]
# 108932 126976.0 [127119.0]
# all manually computed delays where within +- 2 minutes of the computed delays(the discrepancy can be attributed to the website using minutes and the api using seconds)