import unittest
import subprocess
import sys

class TestManagePy(unittest.TestCase):

    def run_command(self, command):
        """指定されたコマンドを実行し、その出力を返す"""
        manage_py_path = "manage.py"
        full_command = [sys.executable, manage_py_path] + command
        
        result = subprocess.run(
            full_command,
            capture_output=True,
            text=True
        )
        return result

    def test_make_command(self):
        """python manage.py make のテスト"""
        result = self.run_command(["make"])
        self.assertIn("`make`コマンドが実行されました。", result.stdout)
        self.assertEqual(result.returncode, 0, f"Expected exit code 0, but got {result.returncode}. Stderr: {result.stderr}")

    def test_list_command(self):
        """python manage.py list のテスト"""
        result = self.run_command(["list"])
        self.assertIn("`list`コマンドが実行されました。", result.stdout)
        self.assertEqual(result.returncode, 0, f"Expected exit code 0, but got {result.returncode}. Stderr: {result.stderr}")

    def test_config_command(self):
        """python manage.py config のテスト"""
        test_file = "dummy_file.md"
        result = self.run_command(["config", test_file])
        self.assertIn("`config`コマンドが実行されました。", result.stdout)
        self.assertIn(f"設定ファイルパス: {test_file}", result.stdout)
        self.assertEqual(result.returncode, 0, f"Expected exit code 0, but got {result.returncode}. Stderr: {result.stderr}")

    def test_test_command(self):
        """python manage.py test のテスト"""
        result = self.run_command(["test"])
        self.assertIn("`test`コマンドが実行されました。", result.stdout)
        self.assertEqual(result.returncode, 0, f"Expected exit code 0, but got {result.returncode}. Stderr: {result.stderr}")

    def test_version_command(self):
        """python manage.py version のテスト"""
        result = self.run_command(["version"])
        self.assertIn("`version`コマンドが実行されました。", result.stdout)
        self.assertEqual(result.returncode, 0, f"Expected exit code 0, but got {result.returncode}. Stderr: {result.stderr}")

    def test_no_command(self):
        """引数なしで実行した場合のテスト"""
        result = self.run_command([])
        self.assertIn("usage:", result.stderr)
        self.assertNotEqual(result.returncode, 0)

if __name__ == '__main__':
    unittest.main()
