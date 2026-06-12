##FILE 1 score_processor.py class ScoreProcessor:
def process_score_file(self, file_path: str) -> int:
try:
with open(file_path, "r") as file:
content = file.read().strip()
score = int(content) result =
score * 10

except FileNotFoundError:
print("Error: File not found.")
raise

except ValueError:
print("Error: Invalid number format in file.")
raise

else:
print("Data processed successfully")
print(f"Calculated Score: {result}") return
result

finally:
print("File cleanup completed")
##FILE 2 mian.py

from score_processor import ScoreProcessor

processor = ScoreProcessor()

result = processor.process_score_file("score.txt")

print("Final Result:", result)

## FILE 3 score.txt

7

## FILE 4 test_score_processor.py

import pytest from score_processor import
ScoreProcessor

def test_process_score_file_success(tmp_path):
test_file = tmp_path / "score.txt"
test_file.write_text("7")

processor = ScoreProcessor()

result = processor.process_score_file(str(test_file))

assert result == 70

def test_process_score_file_missing_file():
processor = ScoreProcessor()

with pytest.raises(FileNotFoundError):
processor.process_score_file("missing_file.txt")

def test_process_score_file_invalid_data(tmp_path):
test_file = tmp_path / "bad_score.txt"
test_file.write_text("abc")

processor = ScoreProcessor()

with pytest.raises(ValueError):
processor.process_score_file(str(test_file))