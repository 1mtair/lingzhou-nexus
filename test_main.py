# test_main.py —— 灵枢 Nexus 自动测试用例（仅用标准库 unittest）
import builtins
import importlib
import io
import os
import sys
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import tools


def run_main(commands):
    """用给定的输入序列运行一次 main.py，返回控制台输出"""
    if "main" in sys.modules:
        del sys.modules["main"]
    it = iter(commands)
    real_input = builtins.input
    builtins.input = lambda prompt="": next(it)
    buf = io.StringIO()
    try:
        with redirect_stdout(buf):
            importlib.import_module("main")
    finally:
        builtins.input = real_input
    return buf.getvalue()


class TestTools(unittest.TestCase):
    """tools.py 纯函数测试"""

    def test_say_hello(self):
        self.assertEqual(tools.say_hello(), "你好呀！")

    def test_add(self):
        self.assertEqual(tools.add(2, 3), 5)
        self.assertEqual(tools.add(-4, 4), 0)

    def test_multiply(self):
        self.assertEqual(tools.multiply(7, 8), 56)
        self.assertEqual(tools.multiply(0, 99), 0)


class TestMainFlow(unittest.TestCase):
    """main.py 主流程测试"""

    def test_hello_add_multiply(self):
        out = run_main(["你好", "加法", "12", "30",
                        "乘法", "7", "8", "历史", "退出"])
        self.assertIn("你好呀！", out)
        self.assertIn("42", out)
        self.assertIn("56", out)
        self.assertIn("('加法', 42)", out)
        self.assertIn("('乘法', 56)", out)

    def test_non_integer_input(self):
        """非整数输入应提示且不崩溃"""
        out = run_main(["加法", "5", "abc", "退出"])
        self.assertIn("请输入整数", out)
        self.assertNotIn("Traceback", out)

    def test_unknown_command(self):
        out = run_main(["天气", "退出"])
        self.assertIn("请输入你好、加法、乘法、历史或退出", out)

    def test_history_empty(self):
        out = run_main(["历史", "退出"])
        self.assertIn("暂无记录", out)

    # ---------- 以下 3 条为本次补充的边界用例 ----------

    def test_history_grows_per_success(self):
        """每成功执行一次，历史就多一条记录"""
        out = run_main(["你好", "加法", "1", "2", "历史", "退出"])
        self.assertIn("[('你好', '你好呀！'), ('加法', 3)]", out)

    def test_exit_not_recorded(self):
        """直接退出时不产生任何应答，也不进历史"""
        out = run_main(["退出"])
        self.assertNotIn("你好呀", out)
        self.assertNotIn("暂无记录", out)

    def test_mixed_sequence_order(self):
        """加法与乘法混用时，历史顺序与执行顺序一致"""
        out = run_main(["加法", "1", "2", "乘法", "3", "4", "历史", "退出"])
        self.assertIn("[('加法', 3), ('乘法', 12)]", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
