import json
import tempfile
import unittest
from pathlib import Path

from tools.build_question_bank import build_questions, write_questions


class BuildQuestionBankTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)

        sql_project = self.root / "exercises" / "01-sample-sql"
        sql_project.mkdir(parents=True)
        (sql_project / "README.md").write_text(
            "# 1. Sample SQL\n\n> Medium-1 15 mins\n\n## 题目\n\nReturn rows.\n\n## Database Schema\n\nA sample table.\n\n## 直观理解\n\nThink of rows as cards.\n\n## 关键观察\n\n- Filter first.\n\n## 查询步骤\n\n1. Read cards.\n2. Keep matching cards.\n\n## 举例走一遍\n\nInput has three rows; only one matches.\n\n## 复杂度推导\n\nO(n) scan.\n\n## 替代方案与权衡\n\n- Subquery: slower.\n\n## SQL 答案\n\n```sql\nSELECT * FROM rows;\n```\n\n## 运行测试\n\n```bash\npython3 -m unittest -v test_solution.py\n```\n\n---\n\n[下一题: 2. Second](../02-second/README.md) →\n",
            encoding="utf-8",
        )
        (sql_project / "solution.sql").write_text("SELECT * FROM rows;\n", encoding="utf-8")
        (sql_project / "test_solution.py").write_text("pass\n", encoding="utf-8")

        programming_project = self.root / "programming-projects" / "01-sample-programming"
        programming_project.mkdir(parents=True)
        (programming_project / "README.md").write_text(
            "# 1. Sample Programming\n\n> 难度与建议用时：Easy-1 10 mins\n\narray\n\n## 题目\n\nReturn an item.\n\n## 直观理解\n\nScan the list.\n\n## 关键观察\n\n- Key insight.\n\n## 算法步骤\n\n1. Step one.\n\n## 举例走一遍\n\nExample walkthrough.\n\n## 复杂度推导\n\n`O(n)`\n\n## 替代方案与权衡\n\nAlternative.\n\n## 代码与测试\n\nSee `solution.py`.\n\n---\n\n[下一题: 2. Second](../02-second/README.md) →\n",
            encoding="utf-8",
        )
        (programming_project / "solution.py").write_text("def solution():\n    return 1\n", encoding="utf-8")
        (programming_project / "test_solution.py").write_text("pass\n", encoding="utf-8")

        expert_project = self.root / "programming-projects" / "02-expert-programming"
        expert_project.mkdir(parents=True)
        (expert_project / "README.md").write_text(
            "# 2. Expert Programming\n\n## 题目\n\nReturn expert item.\n\n## 直观理解\n\nExpert concept.\n\n## 代码与测试\n\nSee `solution.py`.\n",
            encoding="utf-8",
        )
        (expert_project / "solution.py").write_text("def solution():\n    return 2\n", encoding="utf-8")

        questions_dir = self.root / "programming-questions"
        questions_dir.mkdir(parents=True)
        (questions_dir / "02-expert-programming.md").write_text(
            "# 2. Expert Programming\n\n> 难度与建议用时：Expert-1 45 mins\n",
            encoding="utf-8",
        )

    def tearDown(self):
        self.tempdir.cleanup()

    def test_build_questions_discovers_sql_and_programming_projects(self):
        records = build_questions(self.root)

        self.assertEqual([(record["domain"], record["number"]) for record in records], [("sql", 1), ("programming", 1), ("programming", 2)])
        self.assertEqual(records[0]["answerLanguage"], "sql")
        self.assertEqual(records[1]["answerLanguage"], "python")
        self.assertEqual(records[1]["difficulty"], "Easy-1")
        self.assertEqual(records[2]["difficulty"], "Expert-1")
        self.assertEqual(records[2]["duration"], "45 mins")
        self.assertIn("Think of rows as cards", records[0]["explanationMarkdown"])
        self.assertNotIn("Subquery", records[0]["promptMarkdown"])
        self.assertIn("Database Schema", records[0]["promptMarkdown"])
        self.assertEqual(records[0]["prevId"], None)
        self.assertEqual(records[0]["nextId"], "sql-02")
        self.assertIn("Return an item", records[1]["promptMarkdown"])
        self.assertIn("Scan the list", records[1]["explanationMarkdown"])
        self.assertNotIn("See `solution.py`", records[1]["explanationMarkdown"])
        self.assertIn("See `solution.py`", records[1]["notesMarkdown"])
        self.assertNotIn("下一题", records[1]["notesMarkdown"])
        self.assertNotIn("---", records[1]["notesMarkdown"])
        self.assertEqual(records[1]["prevId"], None)
        self.assertEqual(records[1]["nextId"], "programming-02")
        self.assertIn("数组", records[1]["topics"])

    def test_write_questions_emits_valid_json(self):
        output = self.root / "site" / "data" / "questions.json"

        write_questions(self.root, output)

        payload = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(payload["questions"][0]["title"], "Sample SQL")
        self.assertEqual(payload["questions"][1]["answer"], "def solution():\n    return 1")
        self.assertEqual(payload["questions"][2]["difficulty"], "Expert-1")

