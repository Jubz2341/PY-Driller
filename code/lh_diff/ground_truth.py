import os
import json
from typing import Dict, List, Any, Tuple

class GroundTruth:

    _json_file_path = os.path.join("data", "ground_truth.json")

    try:
        with open(_json_file_path, "r") as f:
            GROUND_TRUTH = json.load(f)
    except Exception:
        GROUND_TRUTH = {}

    @staticmethod
    def load_ground_truth(old_file: str, new_file: str) -> Dict[int, List[int]]:
        """
        Return mapping formatted for evaluator:
        { old_index (0-based): [new_index (0-based)] }
        """
        test_id, old_ver = GroundTruth._extract_version_info(old_file)
        _, new_ver = GroundTruth._extract_version_info(new_file)

        version_key = f"v{old_ver}-v{new_ver}"

        try:
            mapping_list = GroundTruth.GROUND_TRUTH[test_id]["lhdiff"][version_key]
        except Exception:
            return {}

        return {old-1: [new-1] for old, new in mapping_list}

    @staticmethod
    def load_bug_truth(old_file: str, new_file: str) -> Dict[str, Any]:
        test_id, old_ver = GroundTruth._extract_version_info(old_file)
        _, new_ver = GroundTruth._extract_version_info(new_file)

        version_key = f"v{old_ver}-v{new_ver}"

        return GroundTruth.GROUND_TRUTH.get(test_id, {}) \
            .get("bug_identifier", {}) \
            .get(version_key, {})

    @staticmethod
    def _extract_version_info(filename: str) -> Tuple[str, str]:
        base = os.path.basename(filename).split(".")[0]
        if "_v" in base:
            p = base.split("_v")
            return p[0], p[1]
        return base, "1"