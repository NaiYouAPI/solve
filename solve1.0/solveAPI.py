import sys
import inspect

class q:
    # ✨ 核心配置：版本与模块名的映射字典
    VERSION_MAP = {
        1.0: "s1_0"
    }

    def __init__(self):
        self.loaded_modules = set()  # 记录已加载的模块，防止重复绑定

    def _bind_module(self, module_name):
        """内部安全加载方法：提取模块函数并绑定到 solve 对象"""
        if module_name in self.loaded_modules:
            return  # 已经加载过，直接跳过

        try:
            module = __import__(module_name)
            self.loaded_modules.add(module_name)

            # ✨ 核心魔法：自动提取并绑定
            for name, func in inspect.getmembers(module, inspect.isfunction):
                setattr(self, name, func)

            print(f"[solveAPI] The module has been successfully loaded: {module_name}")
        except ImportError:
            print(f"FATAL ERROR: Module not found '{module_name}'")
            sys.exit()

    def include_version(self, a):
        # 1. 版本合法性校验
        if a not in self.VERSION_MAP:
            print(f"FATAL ERROR: Unsupported version number {a}")
            sys.exit()

        print(f"[solveAPI] Version initialization is in progress: {a}")

        # 2. ✨ 核心逻辑：精确加载（只加载指定的版本）
        # 直接通过字典获取对应的模块名，不再进行循环遍历
        module_name = self.VERSION_MAP[a]
        self._bind_module(module_name)

# 实例化全局引擎
solve = q()