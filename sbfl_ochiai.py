import glob
import math
import os
import xml.etree.ElementTree as ET
from collections import defaultdict

def parse_coverage_xml(filepath):
    """Returns a set of 'ClassName.MethodName' executed in this test run."""
    tree = ET.parse(filepath)
    root = tree.getroot()
    executed_methods = set()
    
    for cls in root.findall(".//class"):
        class_name = cls.attrib.get("name", "UnknownClass")
        for method in cls.findall(".//method"):
            method_name = method.attrib.get("name", "UnknownMethod")
            # Check if any line in this method has hits > 0
            lines = method.findall(".//line")
            if any(int(line.attrib.get("hits", 0)) > 0 for line in lines):
                executed_methods.add(f"{class_name}.{method_name}")
    return executed_methods

def run_ochiai(results_dir):
    pass_files = glob.glob(os.path.join(results_dir, "pass_*.xml"))
    fail_files = glob.glo"""  """b(os.path.join(results_dir, "fail_*.xml"))
    
    total_failed = len(fail_files)
    if total_failed == 0:
        print("No failing test coverage files found.")
        return

    ef = defaultdict(int)  # Failing tests executing method m
    ep = defaultdict(int)  # Passing tests executing method m
    all_methods = set()

    for f in fail_files:
        methods = parse_coverage_xml(f)
        all_methods.update(methods)
        for m in methods:
            ef[m] += 1

    for p in pass_files:
        methods = parse_coverage_xml(p)
        all_methods.update(methods)
        for m in methods:
            ep[m] += 1

    scores = []
    for m in all_methods:
        if ef[m] == 0:
            continue
        denom = math.sqrt(total_failed * (ef[m] + ep[m]))
        score = ef[m] / denom if denom > 0 else 0.0
        scores.append((m, score, ef[m], ep[m]))

    scores.sort(key=lambda x: x[1], reverse=True)
    
    print(f"{'Rank':<5} {'Method':<55} {'Ochiai':<8} {'ef':<4} {'ep':<4}")
    print("-" * 80)
    for rank, (method, score, f_cnt, p_cnt) in enumerate(scores[:10], 1):
        print(f"{rank:<5} {method:<55} {score:<8.4f} {f_cnt:<4} {p_cnt:<4}")

if __name__ == "__main__":
    # Example usage: folder containing pass_1.xml, fail_1.xml, etc.
    run_ochiai("./coverage_data/bug_3")