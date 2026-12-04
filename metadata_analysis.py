
import os
from datetime import datetime


def analyze_file_metadata(file_path):
    try:
        stat = os.stat(file_path)

        return {
            "filename": os.path.basename(file_path),
            "file_size_kb": round(stat.st_size / 1024, 2),
            "created_time": datetime.fromtimestamp(
                stat.st_ctime
            ).isoformat(),
            "modified_time": datetime.fromtimestamp(
                stat.st_mtime
            ).isoformat(),
            "extension": os.path.splitext(file_path)[1],
            "metadata_note": (
                "Filesystem timestamps may change when "
                "files are copied or downloaded."
            )
        }

    except Exception as error:
        return {"error": str(error)}
